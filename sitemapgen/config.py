import logging

LOGGER = logging.getLogger("sitemapgen")
logging.basicConfig(level=logging.INFO, format="[%(levelname)s] %(message)s")

DEFAULT_MAX_PAGES = 100
MAX_TIMEOUT = 120000  # in milliseconds
ALLOWED_SCHEMES = ("http://", "https://")
ALLOWED_HTML = (".html", ".htm", ".php", ".asp", ".aspx", ".jsp", ".jspx", ".xhtml")