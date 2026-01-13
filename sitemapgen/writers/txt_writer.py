def write_txt(urls: set, output_file: str):
    with open(output_file, "w", encoding="utf-8") as f:
        for url in sorted(urls):
            f.write(url + "\n")
