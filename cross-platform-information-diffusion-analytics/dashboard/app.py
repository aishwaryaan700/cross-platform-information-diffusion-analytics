import streamlit as st
import pandas as pd
import os

# locate project folder
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

data_file = os.path.join(base_dir, "data", "virality_results.csv")

# load dataset
df = pd.read_csv(data_file)

st.title("Cross-Platform Information Diffusion Analytics")

# Top viral topics
st.subheader("Top Viral News Topics")

top_posts = df.sort_values("virality_score", ascending=False).head(10)

st.dataframe(top_posts[["title", "virality_score"]])

# Virality score chart
st.subheader("Virality Score Distribution")

st.bar_chart(df["virality_score"])

# Sentiment analysis chart
st.subheader("Sentiment Distribution")

st.bar_chart(df["sentiment"])

# Information propagation timeline
st.subheader("Information Propagation Timeline")

timeline = df.groupby("hour").size()

st.line_chart(timeline)

# show dataset
st.subheader("Dataset")

st.dataframe(df)