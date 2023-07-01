import pytest
from src.site_crawler import SiteCrawler

def test_timeout_handled(monkeypatch):
    crawler = SiteCrawler()
    import requests
    def mock_get(*args, **kwargs):
        raise requests.exceptions.Timeout("Timeout!")
        
    monkeypatch.setattr(requests, "get", mock_get)
    res = crawler.extract_text("http://example.com")
    assert "Timeout" in res
