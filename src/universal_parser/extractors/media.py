from bs4 import BeautifulSoup
import yt_dlp

class MediaExtractor:
    def extract(self, soup: BeautifulSoup, url: str) -> dict:
        media = {
            "images": self._get_images(soup),
            "videos": self._get_videos(soup),
            "audio": self._get_audio(soup),
            "iframes": self._get_iframes(soup),
            "ytdlp_info": self._get_ytdlp_info(url)
        }
        return media

    def _get_images(self, soup: BeautifulSoup) -> list:
        images = []
        for img in soup.find_all("img"):
            if img.has_attr("src"):
                images.append({
                    "src": img["src"],
                    "alt": img.get("alt", ""),
                    "width": img.get("width", ""),
                    "height": img.get("height", "")
                })
        return images

    def _get_videos(self, soup: BeautifulSoup) -> list:
        videos = []
        for video in soup.find_all("video"):
            sources = []
            for source in video.find_all("source"):
                if source.has_attr("src"):
                    sources.append({
                        "src": source["src"],
                        "type": source.get("type", "")
                    })
            
            video_data = {
                "src": video.get("src", ""),
                "poster": video.get("poster", ""),
                "sources": sources
            }
            videos.append(video_data)
        return videos

    def _get_audio(self, soup: BeautifulSoup) -> list:
        audio_files = []
        for audio in soup.find_all("audio"):
            sources = []
            for source in audio.find_all("source"):
                if source.has_attr("src"):
                    sources.append({
                        "src": source["src"],
                        "type": source.get("type", "")
                    })
            
            audio_data = {
                "src": audio.get("src", ""),
                "sources": sources
            }
            audio_files.append(audio_data)
        return audio_files

    def _get_iframes(self, soup: BeautifulSoup) -> list:
        iframes = []
        for iframe in soup.find_all("iframe"):
            if iframe.has_attr("src"):
                iframes.append({
                    "src": iframe["src"],
                    "width": iframe.get("width", ""),
                    "height": iframe.get("height", "")
                })
        return iframes

    def _get_ytdlp_info(self, url: str) -> dict:
        # Basic yt-dlp extraction for complex sites
        # We use ignoreerrors=True to avoid crashing if it's not a supported site
        ydl_opts = {
            'quiet': True,
            'no_warnings': True,
            'ignoreerrors': True,
            'extract_flat': True, # Don't download, just extract info
            'dump_single_json': True
        }
        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=False)
                if info:
                    # Filter relevant info to avoid huge dumps
                    return {
                        "id": info.get("id"),
                        "title": info.get("title"),
                        "url": info.get("url"), # Direct stream url if available
                        "thumbnail": info.get("thumbnail"),
                        "duration": info.get("duration"),
                        "formats": [
                            {"url": f.get("url"), "ext": f.get("ext"), "resolution": f.get("resolution")} 
                            for f in info.get("formats", []) if f.get("url")
                        ] if "formats" in info else []
                    }
        except Exception:
            pass
        return {}
