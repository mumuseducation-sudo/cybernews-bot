import os
import asyncio
from dotenv import load_dotenv
from telegram import Bot
from feeds import get_latest_articles

# Load environment variables
load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
CHANNEL_ID = os.getenv("CHANNEL_ID")

bot = Bot(token=BOT_TOKEN)

async def send_latest_news():
    articles = get_latest_articles(limit=5)

    for article in articles:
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
                disable_web_page_preview=False
            )
            print(f"Posted: {article['title']}")

            # Wait a few seconds before sending the next article
            await asyncio.sleep(3)

        except Exception as e:
            print(f"Error posting article: {e}")

if __name__ == "__main__":
    asyncio.run(send_latest_news())