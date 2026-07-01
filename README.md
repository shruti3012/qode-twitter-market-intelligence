# Qode Twitter Market Intelligence

## Overview

This project scrapes live tweets from X (Twitter) related to the Indian stock market using Selenium. It performs preprocessing, stores data in CSV and Parquet formats, extracts keywords using TF-IDF, generates simple trading signals, and visualizes the results.

## Features

- Selenium based Twitter scraping
- Automatic scrolling
- Duplicate tweet removal
- Tweet cleaning
- CSV export
- Parquet export
- TF-IDF keyword extraction
- Trading signal generation
- Data visualization
- Logging support

## Project Structure

```
analysis/
processing/
scraper/
storage/
utils/
visualization/
output/
logs/
main.py
requirements.txt
README.md
```

## Installation

```bash
pip install -r requirements.txt
```

## Run

```bash
python main.py
```

## Output Files

- tweets.csv
- tweets.parquet
- tfidf_keywords.csv
- trading_signals.csv
- trading_signals.png

## Technologies

- Python
- Selenium
- Pandas
- Scikit-learn
- Matplotlib