import os
import feedparser
import requests
import time

# === ENVIRONMENT VARIABLES FROM RENDER ===
PAGE_ID = os.getenv("PAGE_ID")
PAGE_TOKEN = os.getenv("PAGE_TOKEN")

# === RSS FEEDS (CAN BE EDITED) ===
RSS_FEEDS = [
    "http://feeds.bbci.co.uk/news/world/rss.xml",
    "https://www.aljazeera.com/xml/rss/all.xml",
    "http://rss.cnn.com/rss/cnn_topstories.rss",
    "http://feeds.reuters.com/Reuters/worldNews"
]

posted_titles = []  # avoids duplicates

def get_latest_news():
    news_list = []

    for url in RSS_FEEDS:
        feed = feedparser.parse(url)
        for entry in feed.entries[:3]:  # each feed top 3
            title = entry.title
            link = entry.link

            if title not in posted_titles:  
                news_list.append((title, link))
                posted_titles.append(title)

    return news_list


def post_to_facebook(message):
    url = f"https://graph.facebook.com/{PAGE_ID}/feed"
    payload = {
        "message": message,
        "access_token": PAGE_TOKEN
    }
    response = requests.post(url, data=payload)
    print(response.json())


def main():
    news_items = get_latest_news()

    for title, link in news_items:
        post_text = f"🌍 BREAKING NEWS\n\n{title}\n\nRead more: {link}"
        print("Posting:", title)
        post_to_facebook(post_text)
        time.sleep(5)  # avoid rate limit


if __name__ == "__main__":
    main()
