import os
import json
import asyncio
from dotenv import load_dotenv
from apscheduler.schedulers.asyncio import AsyncIOScheduler

from telegram import Bot
from feeds import get_latest_articles

# Load environment variables
load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
CHANNEL_ID = os.getenv("CHANNEL_ID")
CHECK_INTERVAL = int(os.getenv("CHECK_INTERVAL", 15))

bot = Bot(token=BOT_TOKEN)

POSTED_FILE = "posted_articles.json"


def load_posted_articles():
    """Load previously posted article links."""
    if os.path.exists(POSTED_FILE):
        with open(POSTED_FILE, "r", encoding="utf-8") as f:
            return set(json.load(f))
    return set()


def save_posted_articles(posted):
    """Save posted article links."""
    with open(POSTED_FILE, "w", encoding="utf-8") as f:
        json.dump(list(posted), f, indent=2)


posted_articles = load_posted_articles()


async def check_news():
    print("Checking for new cybersecurity articles...")

    articles = get_latest_articles(limit=20)

    for article in articles:

        # Skip articles already posted
        if article["link"] in posted_articles:
            continue

        message = (
            f"🚨 <b>{article['title']}</b>\n\n"
            f"📰 <b>Source:</b> {article['source']}\n"
            f"📅 <b>Date:</b> {article['published']}\n\n"
            f"🔗 {article['link']}"
        )

        try:
            await bot.send_message(
                chat_id=CHANNEL_ID,
                text=message,
                parse_mode="HTML",
                disable_web_page_preview=False,
            )

            print(f"Posted: {article['title']}")

            posted_articles.add(article["link"])
            save_posted_articles(posted_articles)

            # Small delay to avoid rate limits
            await asyncio.sleep(3)

        except Exception as e:
            print(f"Error: {e}")


async def main():
    scheduler = AsyncIOScheduler()

    # Run every CHECK_INTERVAL minutes
    scheduler.add_job(
        check_news,
        "interval",
        minutes=CHECK_INTERVAL,
    )

    scheduler.start()

    print(f"Bot started. Checking every {CHECK_INTERVAL} minutes.")

    # Check immediately when the bot starts
    await check_news()

    # Keep the program running
    while True:
        await asyncio.sleep(60)


if __name__ == "__main__":
    asyncio.run(main())