import pandas as pd
import os
from textblob import TextBlob

# locate project root folder
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

data_file = os.path.join(base_dir, "data", "news_articles.csv")

# read dataset
df = pd.read_csv(data_file)

# sentiment analysis based on title
df["sentiment"] = df["title"].apply(
    lambda x: TextBlob(str(x)).sentiment.polarity
)

# convert publish time to datetime
df["published"] = pd.to_datetime(df["published"], errors="coerce")

# extract hour of publishing
df["hour"] = df["published"].dt.hour

# create virality score
df["virality_score"] = (
    df["sentiment"].abs() * 0.5 +
    df.index * 0.01
)

# sort by virality score
df = df.sort_values(by="virality_score", ascending=False)

print("Top viral news topics:")
print(df[["title", "virality_score"]].head(10))

# save results
output_file = os.path.join(base_dir, "data", "virality_results.csv")
df.to_csv(output_file, index=False)

print("Virality analysis complete")