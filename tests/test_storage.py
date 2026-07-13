import json
from pathlib import Path

from src.models import Book
from src.storage import save_csv, save_json


def _book() -> Book:
    return Book(
        title="Test Book",
        price=10.5,
        rating=4,
        availability="In stock",
        category="Fiction",
        url="https://books.toscrape.com/x/1",
        image_url="https://books.toscrape.com/i.jpg",
    )


def test_save_json_writes_valid_records(tmp_path: Path):
    path = tmp_path / "books.json"
    save_json([_book()], path)
    data = json.loads(path.read_text())
    assert data[0]["title"] == "Test Book"
    assert data[0]["price"] == 10.5


def test_save_csv_writes_header_and_row(tmp_path: Path):
    path = tmp_path / "books.csv"
    save_csv([_book()], path)
    lines = path.read_text().strip().splitlines()
    assert lines[0].startswith("title,price,currency,rating")
    assert "Test Book" in lines[1]
