import requests
import pandas as pd
import xml.etree.ElementTree as ET
import os

# locate project root folder
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

data_folder = os.path.join(base_dir, "data")
data_file = os.path.join(data_folder, "news_articles.csv")

# create data folder if it doesn't exist
os.makedirs(data_folder, exist_ok=True)

url = "https://news.google.com/rss/search?q=artificial+intelligence"

response = requests.get(url)

root = ET.fromstring(response.content)

articles = []

for item in root.iter("item"):
    title = item.find("title").text
    link = item.find("link").text
    pub_date = item.find("pubDate").text

    articles.append({
        "title": title,
        "link": link,
        "published": pub_date
    })

df = pd.DataFrame(articles)

df.to_csv(data_file, index=False)

print("News data collected successfully")