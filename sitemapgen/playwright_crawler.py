from playwright.sync_api import sync_playwright, Page
from sitemapgen.url_manager import normalize_url, is_internal
from sitemapgen.utils import is_html_file
from sitemapgen.config import LOGGER, DEFAULT_MAX_PAGES, MAX_TIMEOUT

class DFSPlaywrightCrawler:
    def __init__(self, base_url: str, verbose=True):
        self.base_url = normalize_url(base_url)
        self.verbose = verbose
        self.visited = set()

    def run(self) -> set:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_page()
            self._dfs(page, self.base_url)
            browser.close()
        return self.visited

    def _dfs(self, page: Page, url):
        url = normalize_url(url)
        if len(self.visited) >= DEFAULT_MAX_PAGES:
            return
        if url in self.visited:
            # LOGGER.debug(f"[i] Already visited: {url}")
            return
        # Only recurse if HTML page
        if not is_html_file(url):
            self.visited.add(url)
            if self.verbose:
                LOGGER.info(f"[i] Skipping non-HTML file: {url}")
            return
        try:
            page.goto(url, wait_until="domcontentloaded", timeout=MAX_TIMEOUT)  # 2 minutes
            page.wait_for_load_state("networkidle", timeout=MAX_TIMEOUT)  # wait until network quiet
        except Exception as e:
            if self.verbose:
                LOGGER.warning(f"Failed to load {url}: {e}")
            return

        self.visited.add(page.url)
        if self.verbose:
            LOGGER.info(f"[✔] Visited: {page.url}")

        # Get all clickable links
        links = page.eval_on_selector_all(
            "a[href]",
            "els => els.map(e => e.href)"
        )

        for link in links:
            link = normalize_url(link)
            if is_internal(link, self.base_url) and link not in self.visited:
                self._dfs(page, link)

        # Optional: handle buttons / SPA navigation
        buttons = page.query_selector_all("button, [role='button'], [onclick]")
        for btn in buttons:
            try:
                old_url = page.url
                btn.click()
                page.wait_for_load_state("domcontentloaded", timeout=MAX_TIMEOUT)
                page.wait_for_load_state("networkidle", timeout=MAX_TIMEOUT)  # wait until network quiet
                new_url = page.url
                if is_internal(new_url, self.base_url) and new_url not in self.visited:
                    self._dfs(page, new_url)
                page.goto(old_url, wait_until="domcontentloaded", timeout=MAX_TIMEOUT)
                page.wait_for_load_state("networkidle", timeout=MAX_TIMEOUT)  # wait until network quiet
            except Exception:
                continue
