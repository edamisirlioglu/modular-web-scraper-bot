from bs4 import BeautifulSoup
from .base_scraper import BaseScraper
from datetime import datetime


class Scraper(BaseScraper):
    def __init__(self, config: dict):
        # Initialize parent class and set target URL
        super().__init__(config)
        self.url = "https://quotes.toscrape.com/"


    def scrape(self, headers: dict = None):
        # Send GET request using BaseScraper's helper method
        resp = self._get(self.url, headers=headers)
        # Parse HTML using BeautifulSoup
        soup = BeautifulSoup(resp.text, "html.parser")
        rows = []

        # Loop through each quote container
        for q in soup.select("div.quote"):
            # Extract the quote text
            text = q.select_one("span.text").get_text(strip=True)
            # Extract the author name
            author = q.select_one("small.author").get_text(strip=True)
            # Extract all tags under this quote
            tags = [t.get_text(strip=True) for t in q.select("div.tags a.tag")]
            # Append a structured record (row)
            rows.append({
            "timestamp": datetime.utcnow().isoformat(), # When it was scraped
            "text": text,
            "author": author,
            "tags": ",".join(tags), # Convert list to comma-separated
            "source": self.url
            })


        return rows