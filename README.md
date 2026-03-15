# Cross-Platform Information Diffusion Analytics

## Overview

This project analyzes how information spreads across online platforms using news data. It collects real-time news articles, performs sentiment analysis, and calculates a custom virality score to identify trending topics and analyze information propagation patterns.

The project demonstrates how data analytics can be used to understand digital information diffusion and topic virality.

---

## Key Features

* Automated news data collection using RSS feeds
* Sentiment analysis of news headlines
* Custom Virality Score model
* Information propagation timeline analysis
* Interactive data analytics dashboard using Streamlit

---

## Technologies Used

Python
Pandas
Streamlit
TextBlob
Matplotlib

---

## Project Structure

cross-platform-information-diffusion-analytics

data/
Stores collected news articles and analysis results

scraper/
Scripts for collecting news data

analysis/
Scripts for sentiment analysis and virality score calculation

dashboard/
Streamlit dashboard for visualizing analytics results

notebooks/
Exploratory data analysis notebooks

README.md
Project documentation

---

## Analytics Performed

### Sentiment Analysis

Analyzes the sentiment of news headlines to determine emotional polarity.

### Virality Score

A custom metric used to estimate how viral a topic is based on sentiment intensity and propagation characteristics.

### Information Propagation Timeline

Tracks how frequently news topics appear over time to study information diffusion patterns.

---

## Dashboard

The project includes an interactive Streamlit dashboard that visualizes:

* Top viral news topics
* Virality score distribution
* Sentiment distribution
* Information propagation timeline

---

## How to Run the Project

1. Install dependencies

pip install pandas numpy matplotlib seaborn streamlit textblob requests

2. Collect news data

python scraper/news_scraper.py

3. Run analysis

python analysis/virality_analysis.py

4. Launch dashboard

python -m streamlit run dashboard/app.py

---

## Future Improvements

* Add social media data sources
* Improve virality score algorithm
* Track cross-platform propagation patterns
* Apply machine learning for trend prediction

---

## Author

Aishwarya
Computer Science Engineering Student
