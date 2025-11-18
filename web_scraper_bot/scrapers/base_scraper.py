import requests
from abc import ABC, abstractmethod


class BaseScraper(ABC):
    def __init__(self, config: dict):
        # Store configuration details for the scraper (e.g., URLs, settings)
        self.config = config


@abstractmethod
def scrape(self, headers: dict = None):
    """Scraper implementations override this function and
    Returns list of dict. Each dict represents the row to record."""
    pass


def _get(self, url, headers=None, retry=3, timeout=10):
    for i in range(retry):
        try:
            # Attempt the GET request
            resp = requests.get(url, headers=headers, timeout=timeout)
            resp.raise_for_status() # Raise an error for non-200 responses
            return resp
        except requests.RequestException:
            # If it's the last retry, raise the exception
            if i == retry - 1:
                raise
        
    return None # Fallback (usually won't be reached)