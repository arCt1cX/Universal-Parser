"""
Example: How to use UniversalParser in a real web backend
This is how a user would integrate the parser into their own site.
"""

from flask import Flask, jsonify, request
from src.universal_parser.core import UniversalParser

app = Flask(__name__)
parser = UniversalParser(headless=True)

@app.route('/api/parse', methods=['GET'])
def parse_url():
    """
    API endpoint to parse a URL
    Example: GET /api/parse?url=https://mangabuddy.com/dragon-master&dynamic=true
    """
    url = request.args.get('url')
    dynamic = request.args.get('dynamic', 'false').lower() == 'true'
    
    if not url:
        return jsonify({"error": "URL parameter is required"}), 400
    
    # Parse the URL - returns a Python dict
    result = parser.parse(url, dynamic=dynamic)
    
    # Return as JSON via API (no file saved!)
    return jsonify(result)

@app.route('/api/manga/<manga_id>/chapters', methods=['GET'])
def get_manga_chapters(manga_id):
    """
    Example: Parse manga page and return chapter links
    Example: GET /api/manga/dragon-master/chapters
    """
    url = f"https://mangabuddy.com/{manga_id}"
    result = parser.parse(url, dynamic=True)
    
    # Extract only chapter links
    chapter_links = [
        link for link in result.get("links", []) 
        if "chapter-" in link.get("href", "")
    ]
    
    return jsonify({
        "manga": manga_id,
        "chapters": chapter_links
    })

@app.route('/api/manga/chapter/images', methods=['GET'])
def get_chapter_images():
    """
    Example: Get images from a chapter
    Example: GET /api/manga/chapter/images?url=https://mangabuddy.com/dragon-master/chapter-0
    """
    url = request.args.get('url')
    result = parser.parse(url, dynamic=True)
    
    # Extract only manga page images (filter out ads)
    manga_images = [
        img for img in result.get("media", {}).get("images", [])
        if "mbcdnsat.org" in img.get("src", "") or "mbcdnsau.org" in img.get("src", "")
    ]
    
    return jsonify({
        "url": url,
        "images": manga_images,
        "cookies": result.get("cookies", [])  # Include cookies if needed for protected content
    })

if __name__ == '__main__':
    # Run the API server
    # Users can now call: http://localhost:5000/api/parse?url=...
    app.run(debug=True, port=5000)
