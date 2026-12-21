"""Publish a plain-text copy of Quarto's sitemap after each website render."""

import os
from pathlib import Path
from xml.etree import ElementTree


if __name__ == "__main__":
    output = Path(os.environ.get("QUARTO_PROJECT_OUTPUT_DIR") or "_site")
    sitemap = ElementTree.parse(output / "sitemap.xml")
    namespace = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    urls = [element.text for element in sitemap.findall("sm:url/sm:loc", namespace)]
    if not urls or not all(urls):
        raise ValueError("Expected page URLs in the rendered sitemap.xml")
    (output / "sitemap.txt").write_text("\n".join(urls) + "\n", encoding="utf-8")
