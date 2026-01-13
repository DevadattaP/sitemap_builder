import argparse
from sitemapgen.crawler import CrawlerManager

def main():
    parser = argparse.ArgumentParser(description="Sitemap Generator with Playwright support")
    parser.add_argument("base_url", help="Base URL to crawl")
    parser.add_argument("--format", choices=["xml", "txt"], default="txt", help="Output format")
    parser.add_argument("--output", default="sitemap.txt", help="Output file")
    parser.add_argument("--render", action="store_true", help="Use headless browser rendering (JS/SPAs)")
    parser.add_argument("--verbose", action="store_true", help="Verbose logging")

    args = parser.parse_args()

    crawler = CrawlerManager(
        base_url=args.base_url,
        fmt=args.format,
        output=args.output,
        render=args.render,
        verbose=args.verbose
    )

    crawler.run()

if __name__ == "__main__":
    main()
