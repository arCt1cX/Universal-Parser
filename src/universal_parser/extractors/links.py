from bs4 import BeautifulSoup

class LinkExtractor:
    def extract(self, soup: BeautifulSoup) -> list:
        links = []
        for a in soup.find_all("a"):
            if a.has_attr("href"):
                links.append({
                    "href": a["href"],
                    "text": a.get_text(strip=True),
                    "title": a.get("title", "")
                })
        return links
