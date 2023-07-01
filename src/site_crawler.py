import requests
from bs4 import BeautifulSoup
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

class SiteCrawler:
    def __init__(self):
        self.headers = {
            "User-Agent": "LeadBot/1.0 (+http://yourwebsite.com/bot)"
        }

    def extract_text(self, url):
        print(f"Crawling {url}...")
        try:
            response = requests.get(url, headers=self.headers, timeout=5, verify=False)
            if response.status_code == 200:
                soup = BeautifulSoup(response.text, 'html.parser')
                text = soup.get_text(separator=' ', strip=True)
                return text[:3000]
            else:
                return f"HTTP {response.status_code}"
        except requests.exceptions.Timeout:
            print(f"Timeout crawling {url}")
            return "Error: Timeout"
        except requests.exceptions.SSLError:
            print(f"SSL Error crawling {url}")
            return "Error: SSL Issue"
        except Exception as e:
            print(f"Error crawling {url}: {e}")
            return "Error: Unreachable"

    def crawl_mock(self, url):
        if "broken-ssl" in url:
            return "Error: SSL Issue"
        elif "old-school" in url:
            return "Welcome to our page. Built in 1999. We fix pipes."
        else:
            return "Professional plumbing services. Book online now. Fast and reliable."
