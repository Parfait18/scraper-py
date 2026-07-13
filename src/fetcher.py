"""HTTP layer: browser TLS impersonation + retry/backoff.

All anti-bot concerns live here so the rest of the pipeline stays pure.
"""
from __future__ import annotations

import logging
import time

from curl_cffi import requests
from tenacity import (
    retry,
    retry_if_exception_type,
    stop_after_attempt,
    wait_exponential,
)

from .config import ScraperConfig

logger = logging.getLogger(__name__)


class FetchError(Exception):
    """Raised on a retryable HTTP/network failure."""


class Fetcher:
    """Thin HTTP client impersonating a real Chrome TLS fingerprint."""

    def __init__(self, config: ScraperConfig) -> None:
        self._config = config
        self._session = requests.Session()

    @retry(
        stop=stop_after_attempt(4),
        wait=wait_exponential(multiplier=1.5, min=1, max=30),
        retry=retry_if_exception_type(FetchError),
        reraise=True,
    )
    def get(self, url: str) -> str:
        """Fetch a URL as HTML text, retrying transient failures."""
        try:
            resp = self._session.get(
                url,
                impersonate=self._config.impersonate,
                timeout=self._config.timeout,
            )
        except Exception as exc:  # network-level failure
            logger.warning("Network error on %s: %s", url, exc)
            raise FetchError(str(exc)) from exc

        if resp.status_code == 429 or resp.status_code >= 500:
            raise FetchError(f"HTTP {resp.status_code} for {url}")
        if resp.status_code != 200:
            # Non-retryable: fail fast with a clear message.
            raise RuntimeError(f"Unexpected HTTP {resp.status_code} for {url}")

        time.sleep(self._config.request_delay)  # be polite
        return resp.text

    def close(self) -> None:
        self._session.close()
