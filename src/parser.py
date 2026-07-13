"""HTML parsing: pure functions, easy to unit-test."""
from __future__ import annotations

from urllib.parse import urljoin

from selectolax.parser import HTMLParser

from .config import CATALOGUE_URL

_RATING_MAP = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}


def parse_price(raw: str) -> float:
    """'£51.77' -> 51.77"""
    cleaned = "".join(c for c in raw if c.isdigit() or c == ".")
    return float(cleaned) if cleaned else 0.0


def parse_rating(class_attr: str) -> int:
    """'star-rating Three' -> 3"""
    for word, value in _RATING_MAP.items():
        if word in class_attr:
            return value
    return 0


def parse_listing(html: str, base_url: str = CATALOGUE_URL) -> list[dict]:
    """Extract partial book records from a catalogue listing page."""
    tree = HTMLParser(html)
    books: list[dict] = []
    for pod in tree.css("article.product_pod"):
        link = pod.css_first("h3 a")
        price_node = pod.css_first("p.price_color")
        rating_node = pod.css_first("p.star-rating")
        avail_node = pod.css_first("p.instock.availability")
        img_node = pod.css_first("div.image_container img")

        href = link.attributes.get("href", "") if link else ""
        img_src = img_node.attributes.get("src", "") if img_node else ""
        books.append(
            {
                "title": (link.attributes.get("title", "") if link else "").strip(),
                "price": parse_price(price_node.text()) if price_node else 0.0,
                "rating": parse_rating(rating_node.attributes.get("class", ""))
                if rating_node
                else 0,
                "availability": avail_node.text().strip() if avail_node else "",
                "url": urljoin(base_url, href),
                "image_url": urljoin(base_url, img_src),
            }
        )
    return books


def parse_category(html: str) -> str:
    """Read the category from a product detail page breadcrumb."""
    tree = HTMLParser(html)
    crumbs = tree.css("ul.breadcrumb li a")
    # Home > Books > <Category> > (title, not a link)
    if len(crumbs) >= 3:
        return crumbs[2].text().strip()
    return "Unknown"
