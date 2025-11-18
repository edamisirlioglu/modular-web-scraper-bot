# modular-web-scraper-bot
Modular, plug-in based Python web scraping framework. Write a separate module for each site and run it easily.

# 🕸️ Modular Web Scraper Bot

Modular Web Scraper Bot is a flexible, plug-in-based Python scraping framework designed to extract data from different websites. You can easily scale and manage your project by writing a separate Python module (scraper) for each website.

## ✨ Key Features

* **Modular Architecture:** Write your own scraping logic for each target site (`quotes`, `news`, etc.) in a file (`scrapers/<site>_scraper.py`).
* **Command-Line Control:** Easily determine which scraper to run.
* **One-Time or Continuous Run:** Option to run it once or continuously at set intervals with the `--once` flag.
* **User-Agent Rotation:** Support for randomizing the User-Agent on each request to make it harder to identify as a bot (managed via `config.json`). * **Data Saving:** Automatically saves collected data to CSV and Excel files (`data.csv`, `data.xlsx`).
* **Deduplication:** Ability to perform deduplication on a key basis to prevent re-saving of the same data.

## ⚙️ Requirements

The project uses the following libraries to extract and process data from web pages:
* [cite_start]`requests` [cite: 1]
* [cite_start]`beautifulsoup4` [cite: 1] (For HTML/XML parsing)
* [cite_start]`pandas` [cite: 1] (For data processing and writing to CSV/Excel)
* [cite_start]`openpyxl` [cite: 1] (For writing to Excel files)

## 🚀 Installation and Operation

### Step 1: Creating and Activating a Virtual Environment

```bash
python -m venv venv
# Linux/macOS
source venv/bin/activate
# Windows
venv\Scripts\activate
