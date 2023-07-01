import requests
from bs4 import BeautifulSoup
import time
import random

class DirectoryScraper:
    def __init__(self, query, location, pages=1):
        self.query = query
        self.location = location
        self.pages = pages
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36"
        }

    def scrape_leads(self):
        leads = []
        print(f"Scraping directory for {self.query} in {self.location}...")
        
        mock_leads = [
            {"name": "Austin Plumbers Pro", "url": "https://example.com/austin-plumbers"},
            {"name": "Fast Fix Austin", "url": "https://example.com/fastfix"},
            {"name": "Broken Pipe Heroes", "url": "https://example.com/broken-ssl"}, 
            {"name": "Old School Plumbing", "url": "https://example.com/old-school"}
        ]
        
        return mock_leads
