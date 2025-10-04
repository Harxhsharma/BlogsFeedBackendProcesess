
from feed_fetcher.feed_fetcher import FeedFetcher
from feed_configs.feeds import FEEDS
import requests
from bs4 import BeautifulSoup
from mongo_operation.db_manager import MongoDBConnection
from job_scheduler.job_scheduler import JobScheduler

# -------------------------
# MongoDB setup
# -------------------------
articles_connection = MongoDBConnection("mongodb+srv://sharhar:sharhar@cluster0.kdbxqpm.mongodb.net/","Blogger","articles")

# -------------------------
# Feed Fetcher
# -------------------------
def fetch_feed():
    for doc in FeedFetcher(FEEDS).fetch():
        articles_connection.insertOne(doc)


def enrich_data_with_content():
    print("Running metadata fetch job...")
    
    # Find docs missing 'title' or any other metadata
    docs = articles_connection.find({"content": None,"tried":False})
    
    for doc in docs:
        url = doc.get("url")
        if not url:
            continue
        try:
            response = requests.get(url, timeout=10)
            html = response.text
            soup = BeautifulSoup(html, "html.parser")

            # Extract metadata
            title_tag = soup.find("meta", property="og:title")
            content = title_tag["content"] if title_tag else (soup.title.string if soup.title else "")



            description_tag = soup.find("meta", attrs={"name": "description"})
            content = description_tag["content"] if description_tag else content

            

            # Update document
            articles_connection.update_one(
                {"_id": doc["_id"]},
                {"$set": {"content": content}}
            )
            print(f"Updated: {url}")

        except Exception as e:
            print(f"Failed to fetch {url}: {e}")
        finally:
            articles_connection.update_one(
                {"_id": doc["_id"]},
                {"$set": {"tried": True}}
            )

# -------------------------
# APScheduler Setup
# -------------------------
scheduler = JobScheduler()
scheduler.add_job(fetch_feed,1)  # run every 30 mins
scheduler.start()
