from bs4 import BeautifulSoup

class MetadataExtractor:
    def extract(self, soup: BeautifulSoup) -> dict:
        metadata = {
            "title": self._get_title(soup),
            "description": self._get_meta_content(soup, "description"),
            "keywords": self._get_meta_content(soup, "keywords"),
            "og": self._get_og_tags(soup),
            "twitter": self._get_twitter_cards(soup),
            "favicon": self._get_favicon(soup)
        }
        return metadata

    def _get_title(self, soup: BeautifulSoup) -> str:
        if soup.title:
            return soup.title.string
        return ""

    def _get_meta_content(self, soup: BeautifulSoup, name: str) -> str:
        meta = soup.find("meta", attrs={"name": name})
        if meta and meta.has_attr("content"):
            return meta["content"]
        return ""

    def _get_og_tags(self, soup: BeautifulSoup) -> dict:
        og_tags = {}
        for meta in soup.find_all("meta", property=lambda x: x and x.startswith("og:")):
            if meta.has_attr("content"):
                og_tags[meta["property"][3:]] = meta["content"]
        return og_tags

    def _get_twitter_cards(self, soup: BeautifulSoup) -> dict:
        twitter_tags = {}
        for meta in soup.find_all("meta", attrs={"name": lambda x: x and x.startswith("twitter:")}):
            if meta.has_attr("content"):
                twitter_tags[meta["name"][8:]] = meta["content"]
        return twitter_tags

    def _get_favicon(self, soup: BeautifulSoup) -> str:
        link = soup.find("link", rel=lambda x: x and "icon" in x.lower())
        if link and link.has_attr("href"):
            return link["href"]
        return ""
