# Universal Parser

A powerful Python library for extracting structured data from any website. Parse metadata, media (images, videos, audio), iframes, links, and session cookies with a single, universal API.

## ✨ Features

- **Universal Extraction**: Works on any website without site-specific code
- **Dynamic Content Support**: Renders JavaScript-heavy sites using Playwright
- **Media Detection**: Automatically finds images, videos, audio files, and iframes
- **Protected Content Handling**: Extracts session cookies and tokens for authenticated resources
- **Metadata Parsing**: Captures titles, descriptions, OpenGraph tags, Twitter cards, and favicons
- **Granular API**: Extract only what you need (images, metadata, links)
- **Smart User-Agent Rotation**: Avoids basic blocking mechanisms
- **yt-dlp Integration**: Enhanced video/audio extraction for supported platforms

## 🚀 Quick Start

### Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/Universal-Parser.git
cd Universal-Parser

# Install dependencies
pip install -r requirements.txt

# Install Playwright browsers (for dynamic content)
playwright install
```

### Basic Usage

```python
from src.universal_parser.core import UniversalParser

# Initialize the parser
parser = UniversalParser()

# Parse any URL
result = parser.parse("https://example.com", dynamic=True)

# Access extracted data
print(result['metadata']['title'])
print(result['media']['images'])
print(result['links'])
```

## 📚 Usage Examples

### Extract All Data

```python
from src.universal_parser.core import UniversalParser

parser = UniversalParser()

# Complete extraction with dynamic rendering
data = parser.parse("https://example.com", dynamic=True)

# Access different data types
metadata = data['metadata']    # Title, description, OG tags, etc.
images = data['media']['images']    # All images on the page
videos = data['media']['videos']    # Video elements
iframes = data['media']['iframes']  # Embedded content (video players, etc.)
links = data['links']          # All hyperlinks
cookies = data['cookies']      # Session cookies for protected content
```

### Extract Only Images

```python
# Granular extraction - only images
media = parser.extract_media("https://example.com", dynamic=True)
images = media['images']

# Filter images by domain (e.g., exclude ads)
content_images = [img for img in images if 'cdn.example.com' in img['src']]
```

### Extract Only Metadata

```python
# Get only metadata (faster, no media parsing)
metadata = parser.extract_metadata("https://example.com")

print(metadata['title'])
print(metadata['description'])
print(metadata['og'])  # OpenGraph tags
```

### Handle Protected Content

Many video platforms protect their streams with session cookies or tokens. The parser handles this automatically:

```python
# Parse a page with protected video content
result = parser.parse("https://video-site.com/watch/12345", dynamic=True)

# Get the video player iframe
video_iframe = result['media']['iframes'][0]['src']

# Get session cookies needed to access it
cookies = result['cookies']

# Now you can use these cookies to access the protected resource
# For example, pass them to your video player or download tool
```

### Static vs Dynamic Parsing

```python
# Static parsing (fast, no JavaScript)
result = parser.parse("https://simple-site.com", dynamic=False)

# Dynamic parsing (renders JavaScript, slower but more complete)
result = parser.parse("https://modern-app.com", dynamic=True)
```

## 🏗️ Integration Examples

### REST API Backend

```python
from flask import Flask, jsonify, request
from src.universal_parser.core import UniversalParser

app = Flask(__name__)
parser = UniversalParser()

@app.route('/api/parse', methods=['GET'])
def parse_url():
    url = request.args.get('url')
    dynamic = request.args.get('dynamic', 'true').lower() == 'true'
    
    result = parser.parse(url, dynamic=dynamic)
    return jsonify(result)

@app.route('/api/images', methods=['GET'])
def get_images():
    url = request.args.get('url')
    media = parser.extract_media(url, dynamic=True)
    return jsonify(media['images'])

if __name__ == '__main__':
    app.run(port=5000)
```

### Database Storage

```python
from pymongo import MongoClient
from src.universal_parser.core import UniversalParser

parser = UniversalParser()
db = MongoClient()['myapp']

def cache_page_data(url):
    # Parse and store in database
    data = parser.parse(url, dynamic=True)
    db.pages.update_one(
        {'url': url},
        {'$set': data},
        upsert=True
    )
    return data
```

### Batch Processing

```python
from concurrent.futures import ThreadPoolExecutor
from src.universal_parser.core import UniversalParser

def parse_urls(urls):
    parser = UniversalParser()
    
    def parse_single(url):
        return parser.parse(url, dynamic=True)
    
    with ThreadPoolExecutor(max_workers=5) as executor:
        results = list(executor.map(parse_single, urls))
    
    return results
```

## 📖 API Reference

### `UniversalParser`

#### `__init__(headless=True)`
Initialize the parser.

**Parameters:**
- `headless` (bool): Run browser in headless mode (default: True)

#### `parse(url, dynamic=False)`
Extract all data from a URL.

**Parameters:**
- `url` (str): URL to parse
- `dynamic` (bool): Use Playwright for JavaScript rendering (default: False)

**Returns:**
- `dict` with keys: `url`, `metadata`, `media`, `links`, `cookies`

#### `extract_metadata(url, dynamic=False)`
Extract only metadata.

**Returns:**
- `dict` with keys: `title`, `description`, `keywords`, `og`, `twitter`, `favicon`

#### `extract_media(url, dynamic=False)`
Extract only media.

**Returns:**
- `dict` with keys: `images`, `videos`, `audio`, `iframes`, `ytdlp_info`

#### `extract_links(url, dynamic=False)`
Extract only links.

**Returns:**
- `list` of dicts with keys: `href`, `text`, `title`

## ⚙️ Configuration

### Timeout Adjustment

For heavy sites, you may need to increase Playwright's timeout:

```python
# Modify src/universal_parser/core.py
page.goto(url, wait_until="networkidle", timeout=60000)  # 60 seconds
```

### Custom User Agent

```python
from fake_useragent import UserAgent

parser = UniversalParser()
parser.ua = UserAgent()  # Customize as needed
```

## 🎯 Use Cases

- **Content Aggregation**: Build a content aggregator or news reader
- **Media Extraction**: Download images, videos, or audio from websites
- **SEO Analysis**: Extract metadata and structured data for SEO tools
- **Web Scraping**: General-purpose web scraping with a simple API
- **Archive Tools**: Create archives of web pages with all resources
- **Video Platforms**: Build video streaming platforms that aggregate content
- **Manga/Comic Readers**: Extract chapters and images from online readers
- **Research Tools**: Collect data from multiple sources for analysis

## 🛡️ Limitations

- **Anti-Bot Protection**: Sites with strong anti-bot measures (e.g., Cloudflare, reCAPTCHA) may block requests
- **Login Required**: The parser doesn't handle login flows (you'll need to provide cookies manually)
- **Rate Limiting**: No built-in rate limiting - implement your own for production use
- **Legal**: Always respect robots.txt and terms of service

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📄 License

MIT License - see [LICENSE](LICENSE) file for details

## 🙏 Acknowledgments

- [Playwright](https://playwright.dev/) - Browser automation
- [BeautifulSoup](https://www.crummy.com/software/BeautifulSoup/) - HTML parsing
- [yt-dlp](https://github.com/yt-dlp/yt-dlp) - Video extraction
- [fake-useragent](https://github.com/fake-useragent/fake-useragent) - User agent rotation

---

**Note**: This tool is for educational purposes. Always respect website terms of service and robots.txt when using this parser.
