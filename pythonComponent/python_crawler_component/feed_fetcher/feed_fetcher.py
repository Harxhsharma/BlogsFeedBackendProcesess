# feed_fetcher.py
import feedparser
import hashlib
from datetime import datetime

class FeedFetcher:
    def __init__(self, feeds):
        self.feeds = feeds

    def hash_string(self, content):
        return hashlib.sha256(content.encode()).hexdigest()

    def fetch(self):
        print(f"Fetching feeds at {datetime.utcnow()}")
        for feed_info in self.feeds:
            feed = feedparser.parse(feed_info["feed_url"])
            for entry in feed.entries:
                yield {
                    "source": feed_info,
                    "title": entry.get("title"),
                    "link": entry.get("link"),
                    "author": entry.get("author", "Unknown"),
                    "published_at": int(datetime(*entry.published_parsed[:6]).timestamp()) if "published_parsed" in entry else None,
                    "summary": entry.get("summary", ""),
                    "categories": [tag.term for tag in entry.get("tags", [])] if "tags" in entry else [],
                    "fetched_at": datetime.utcnow(),
                    "title_link_hash": self.hash_string(entry.get("title", "") + entry.get("link", "")),
                    "content":None,
                    "tried":False
                }
