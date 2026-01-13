# 🗺️ Sitemap Builder

A modular, extensible sitemap generator for websites that do not provide a sitemap, robots.txt, or index pages, including JavaScript-heavy and SPA-based websites.

This project is intentionally designed as a clean, non-trivial web crawler to demonstrate real-world crawling challenges and solutions.

## 📌 Background & Motivation

Many websites:

- Do not expose sitemap.xml
- Do not expose robots.txt
- Load content dynamically using JavaScript
- Use client-side routing (SPA)
- Load navigation via includes, partials, or runtime DOM changes

Traditional sitemap generators often fail on such sites.

This project was built to:

- Crawl static + dynamic websites
- Handle HTML, JS, SPA routes
- Avoid cyclic crawling
- Produce clean, standards-compliant sitemaps
- Be modular, readable, and extensible

## ✨ Features

- Command-line interface
- Static HTML crawling
- JavaScript route extraction
- Playwright-powered dynamic rendering
- SPA route detection
- Cycle avoidance
- Fragment (#) normalization
- Domain scoping
- Output formats: XML, TXT
- Verbose logging
- Clean modular architecture

## 🚀 Installation

1. Clone the repository

    ```bash
    git clone https://github.com/DevadattaP/sitemap_builder.git
    cd sitemap_builder
    ```

2. Create virtual environment

    ```bash
    python -m venv venv
    source venv/bin/activate
    ```

3. Install dependencies

    ```bash
    pip install -r requirements.txt
    ```

4. Install Playwright browsers (required for --render)

    ```bash
    playwright install
    ```

## 🏃 Running the Crawler

``` bash
python -m sitemapgen.cli https://example.com --format xml --output sitemap.xml --render --verbose
```

## ⚙️ CLI Options

| Argument | Description
|----------|-------------
| base_url | Website base URL
| --format | Output format (xml, txt) (Default: txt)
| --output | Output file path (Default: sitemap.txt)
| --render | Enable Playwright rendering
| --verbose| Enable logs

## 📂 Project Structure

```bash
sitemapgen/
│
├── cli.py                  # CLI entry point
├── crawler.py              # Static crawler engine
├── playwright_crawler.py   # Rendered crawler (SPA)
├── url_manager.py          # URL normalization & scope checks
├── utils.py                # Helpers
├── config.py               # Defaults & logging
│
├── writers/
│   ├── __init__.py
│   ├── xml_writer.py       # XML sitemap writer
│   └── txt_writer.py       # TXT sitemap writer
│
└── __init__.py
```

🔗 URL Normalization (Critical)

All URLs are normalized to:

- Remove fragments (#section)
- Normalize trailing slashes
- Lowercase hostname & scheme
- Deduplicate paths

This prevents:

- Duplicate pages
- Infinite loops
- SPA fragment pollution

## 🌐 Scope Control

The crawler:

- Only crawls internal URLs
- Skips:

  - mailto:
  - tel:
  - External domains
  - Non-HTML files (PDFs, images, binaries)

## 📄 Output Formats

TXT

```bash
https://example.com
https://example.com/about
https://example.com/contact
```

XML (Sitemap protocol)

```bash
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url>
    <loc>https://example.com</loc>
  </url>
</urlset>
```

## 🧪 Dynamic & SPA Handling

When --render is enabled:

- Pages are loaded in a headless Chromium browser
- JavaScript is executed
- DOM mutations are detected
- Client-side routing is followed
- Buttons and dynamic links are explored (DFS)

## ⚠️ Known Limitations

- JavaScript route extraction is heuristic-based
- Infinite scrolling is not followed
- Authentication-required pages are not supported
- Heavy SPAs may be slow with --render

These are intentional tradeoffs to keep the crawler predictable and educational.

## 🛠 Future Improvements

- Infinite scroll support
- Canonical tag detection
- robots.txt compliance
- Sitemap index generation
- Async crawling
- Click heuristics for SPAs

## Contribute

Contributions, issues, and feature requests are welcome!
