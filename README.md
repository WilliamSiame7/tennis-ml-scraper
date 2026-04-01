# 🎾 Tennis Top 100 ML Scraper

A robust data pipeline designed to scrape career match statistics for the ATP Top 100 players. This project uses **Firecrawl** to handle complex web rendering and **BeautifulSoup** to parse statistical data into an ML-ready CSV format.

## 🚀 Features
- **Batch Processing**: Splits the Top 100 players into three batches (34, 33, 33) to optimize local resource usage and bypass timeouts.
- **Dynamic Parsing**: Specifically targets match-level data including Ace percentages and Break Point statistics.
- **Data Deduplication**: The exporter automatically handles overlapping data to ensure a clean dataset.

## 🛠 Setup & Usage
1. **Prerequisites**: Ensure you have a local instance of [Firecrawl](https://github.com/mendableai/firecrawl) running.
2. **Install Dependencies**:
   ```bash
   pip install pandas beautifulsoup4 requests
