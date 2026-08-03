import feedparser

# Cybersecurity RSS feeds
RSS_FEEDS = [
    # News
    "https://feeds.feedburner.com/TheHackersNews",
    "https://www.bleepingcomputer.com/feed/",
    "https://krebsonsecurity.com/feed/",
    "https://www.darkreading.com/rss.xml",
    "https://hackread.com/feed/",
    "https://www.securityweek.com/feed/",
    "https://www.helpnetsecurity.com/feed/",
    "https://www.csoonline.com/feed/",
    "https://cybersecuritynews.com/feed/",
    "https://www.infosecurity-magazine.com/feed/",

    # Research
    "https://www.schneier.com/feed/atom/",
    "https://grahamcluley.com/feed/",
    "https://isc.sans.edu/rssfeed_full.xml",
    "https://securelist.com/feed/",
    "https://news.sophos.com/en-us/category/security-operations/feed/",
    "https://blog.talosintelligence.com/rss/",
    "https://unit42.paloaltonetworks.com/feed/",
    "https://www.malwarebytes.com/blog/feed",
    "https://security.googleblog.com/feeds/posts/default",
    "https://blog.google/threat-analysis-group/rss/",

    # Microsoft
    "https://www.microsoft.com/en-us/security/blog/feed/",

    # Cisco
    "https://blogs.cisco.com/security/feed",

    # CrowdStrike
    "https://www.crowdstrike.com/blog/feed/",

    # SentinelOne
    "https://www.sentinelone.com/blog/feed/",

    # Trend Micro
    "https://www.trendmicro.com/rss/index.xml",

    # Fortinet
    "https://www.fortinet.com/blog/rss",

    # Rapid7
    "https://www.rapid7.com/blog/rss/",

    # Qualys
    "https://blog.qualys.com/feed",

    # Tenable
    "https://www.tenable.com/blog/feed",

    # Check Point
    "https://blog.checkpoint.com/feed/",

    # Avast
    "https://blog.avast.com/rss.xml",

    # ESET
    "https://www.welivesecurity.com/feed/",

    # Kaspersky
    "https://securelist.com/feed/",

    # CISA
    "https://www.cisa.gov/news.xml",

    # NIST
    "https://nvd.nist.gov/feeds/xml/cve/misc/nvd-rss.xml",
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
