"""Central configuration for the scraper."""
from __future__ import annotations

from dataclasses import dataclass

BASE_URL = "https://books.toscrape.com/"
CATALOGUE_URL = "https://books.toscrape.com/catalogue/"


@dataclass(frozen=True)
class ScraperConfig:
    """Immutable scraper settings (fail-fast, explicit)."""

    impersonate: str = "chrome131"   # curl_cffi browser TLS fingerprint
    max_retries: int = 4
    timeout: float = 20.0
    request_delay: float = 0.8       # politeness delay between requests (s)
    max_pages: int = 2


DEFAULT_CONFIG = ScraperConfig()
