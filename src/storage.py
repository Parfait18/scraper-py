"""Persistence: export validated books to JSON and CSV."""
from __future__ import annotations

import csv
import json
from pathlib import Path

from .models import Book

_FIELDS = [
    "title", "price", "currency", "rating", "availability",
    "category", "url", "image_url", "scraped_at",
]


def save_json(books: list[Book], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    data = [json.loads(b.model_dump_json()) for b in books]
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")


def save_csv(books: list[Book], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=_FIELDS)
        writer.writeheader()
        for book in books:
            row = json.loads(book.model_dump_json())
            writer.writerow({k: row[k] for k in _FIELDS})
