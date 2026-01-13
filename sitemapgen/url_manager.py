from urllib.parse import urlparse, urlunparse

def normalize_url(url: str) -> str:
    parsed = urlparse(url)

    # Lowercase scheme + hostname
    scheme = parsed.scheme.lower()
    netloc = parsed.netloc.lower()

    # Remove fragment (#section)
    fragment = ""

    # Normalize path
    path = parsed.path or "/"
    if path != "/":
        path = path.rstrip("/")

    parsed = parsed._replace(
        scheme=scheme,
        netloc=netloc,
        path=path,
        fragment=fragment
    )
    return urlunparse(parsed)

def is_internal(url: str, base_url: str) -> bool:
    return url.startswith(base_url)
