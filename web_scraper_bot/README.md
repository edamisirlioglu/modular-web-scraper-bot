# Web Scraper Bot — Modular


Modular, plugin-like web scraping framework. For each site, you write a `scrapers/<site>_scraper.py` file and run it with `main.py`.

## Runing

python main.py quotes --once
--or to run continuously:
python main.py quotes

## Setup


```bash
python -m venv venv
source venv/bin/activate # Windows: venv\Scripts\activate
pip install -r requirements.txt


