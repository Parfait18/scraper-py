"""Orchestration: turns raw pages into validated Book records."""
from __future__ import annotations

import logging

from .config import CATALOGUE_URL, ScraperConfig
from .fetcher import Fetcher
from .models import Book
from .parser import parse_category, parse_listing

logger = logging.getLogger(__name__)


class ScrapePipeline:
    """Coordinates fetching, parsing and validation."""

    def __init__(self, fetcher: Fetcher, config: ScraperConfig) -> None:
        self._fetcher = fetcher
        self._config = config

    def run(self) -> list[Book]:
        books: list[Book] = []
        for page in range(1, self._config.max_pages + 1):
            url = f"{CATALOGUE_URL}page-{page}.html"
            logger.info("Fetching listing page %d: %s", page, url)
            html = self._fetcher.get(url)
            for partial in parse_listing(html, url):
                category = self._resolve_category(partial["url"])
                books.append(Book(category=category, **partial))
        logger.info("Scraped %d books across %d page(s)", len(books), self._config.max_pages)
        return books

    def _resolve_category(self, product_url: str) -> str:
        """Follow the detail page to read the book's category."""
        try:
            detail_html = self._fetcher.get(product_url)
            return parse_category(detail_html)
        except Exception as exc:  # never let one bad page kill the run
            logger.warning("Category lookup failed for %s: %s", product_url, exc)
            return "Unknown"
