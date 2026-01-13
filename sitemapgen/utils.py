from urllib.parse import urlparse
from sitemapgen.config import ALLOWED_HTML
import os

def is_html_file(url: str) -> bool:
    """
    Returns True if the URL is an HTML page (should recurse), False if non-HTML file
    - URLs ending with .html/.htm are HTML
    - URLs ending with '/' or no extension are also HTML
    """
    path = urlparse(url).path
    ext = os.path.splitext(path)[1].lower()  # includes the dot, e.g. ".html"

    # HTML page if:
    # 1. extension is .html or .htm
    # 2. or path ends with '/' (typical for directory/index pages)
    # 3. or path has no extension
    if ext in ALLOWED_HTML or path.endswith("/") or ext == "":
        return True
    return False
