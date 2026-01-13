import time
from sitemapgen.playwright_crawler import DFSPlaywrightCrawler
from sitemapgen.writers.xml_writer import write_xml
from sitemapgen.writers.txt_writer import write_txt
from sitemapgen.config import LOGGER

class CrawlerManager:
    def __init__(self, base_url, fmt="txt", output="sitemap.txt", render=True, verbose=True):
        self.base_url = base_url
        self.fmt = fmt
        self.output = output
        self.render = render
        self.verbose = verbose

    def run(self):
        # log start time
        start_time = time.time()
        if self.render:
            crawler = DFSPlaywrightCrawler(self.base_url, verbose=self.verbose)
            urls = crawler.run()
        else:
            raise NotImplementedError("Static crawler not implemented in this module")

        if self.fmt == "xml":
            write_xml(urls, self.output)
        elif self.fmt == "txt":
            write_txt(urls, self.output)
        else:
            raise ValueError(f"Unsupported format: {self.fmt}")
        # log end time
        end_time = time.time()
        LOGGER.info(f"[✔] Sitemap generated with {len(urls)} URLs -> {self.output}")
        LOGGER.info(f"Time taken: {end_time - start_time:.2f} seconds")
