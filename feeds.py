import feedparser

# Cybersecurity RSS feeds
RSS_FEEDS = [
    "https://feeds.feedburner.com/TheHackersNews",
    "https://www.bleepingcomputer.com/feed/",
    "https://krebsonsecurity.com/feed/",
    "https://www.darkreading.com/rss.xml",
]

def get_latest_articles(limit=10):
    """
    Fetch the latest articles from all RSS feeds.
    Returns a list of dictionaries.
    """
    articles = []

    for url in RSS_FEEDS:
        try:
            feed = feedparser.parse(url)

            for entry in feed.entries:
                articles.append({
                    "title": entry.get("title", "No Title"),
                    "link": entry.get("link", ""),
                    "published": entry.get("published", "Unknown Date"),
                    "source": feed.feed.get("title", "Unknown Source")
                })

        except Exception as e:
            print(f"Error reading {url}: {e}")

    # Sort by published date if available
    articles = sorted(
        articles,
        key=lambda x: x.get("published", ""),
        reverse=True
    )

    return articles[:limit]


if __name__ == "__main__":
    news = get_latest_articles()

    for article in news:
        print("=" * 50)
        print(f"Source: {article['source']}")
        print(f"Title : {article['title']}")
        print(f"Date  : {article['published']}")
        print(f"Link  : {article['link']}")