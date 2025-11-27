import requests
from bs4 import BeautifulSoup
from fake_useragent import UserAgent
from playwright.sync_api import sync_playwright
from .extractors.metadata import MetadataExtractor
from .extractors.media import MediaExtractor
from .extractors.links import LinkExtractor

class UniversalParser:
    def __init__(self, headless: bool = True):
        self.ua = UserAgent()
        self.headless = headless
        self.metadata_extractor = MetadataExtractor()
        self.media_extractor = MediaExtractor()
        self.link_extractor = LinkExtractor()

    def _get_page_data(self, url: str, dynamic: bool = False):
        frame_urls = []
        cookies = []
        if dynamic:
            with sync_playwright() as p:
                browser = p.chromium.launch(headless=self.headless)
                context = browser.new_context(user_agent=self.ua.random)
                page = context.new_page()
                page.goto(url, wait_until="networkidle")
                content = page.content()
                frame_urls = [f.url for f in page.frames if f.url != "about:blank" and f.url != url]
                cookies = context.cookies()
                browser.close()
                return BeautifulSoup(content, 'html.parser'), frame_urls, cookies
        else:
            headers = {'User-Agent': self.ua.random}
            response = requests.get(url, headers=headers, timeout=10)
            response.raise_for_status()
            return BeautifulSoup(response.content, 'html.parser'), [], []

    def parse(self, url: str, dynamic: bool = False) -> dict:
        try:
            soup, frame_urls, cookies = self._get_page_data(url, dynamic=dynamic)
            
            media = self.media_extractor.extract(soup, url)
            for f_url in frame_urls:
                media['iframes'].append({"src": f_url, "width": "", "height": "", "type": "dynamic_frame"})

            return {
                "url": url,
                "metadata": self.metadata_extractor.extract(soup),
                "media": media,
                "links": self.link_extractor.extract(soup),
                "cookies": cookies # Return cookies for external use
            }
        except Exception as e:
            return {
                "url": url,
                "error": str(e)
            }

    def extract_metadata(self, url: str, dynamic: bool = False) -> dict:
        try:
            soup, _, _ = self._get_page_data(url, dynamic=dynamic)
            return self.metadata_extractor.extract(soup)
        except Exception as e:
            return {"error": str(e)}

    def extract_media(self, url: str, dynamic: bool = False) -> dict:
        try:
            soup, frame_urls, _ = self._get_page_data(url, dynamic=dynamic)
            media = self.media_extractor.extract(soup, url)
            for f_url in frame_urls:
                media['iframes'].append({"src": f_url, "width": "", "height": "", "type": "dynamic_frame"})
            return media
        except Exception as e:
            return {"error": str(e)}

    def extract_links(self, url: str, dynamic: bool = False) -> list:
        try:
            soup, _, _ = self._get_page_data(url, dynamic=dynamic)
            return self.link_extractor.extract(soup)
        except Exception as e:
            return [{"error": str(e)}]
