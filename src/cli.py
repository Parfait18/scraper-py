"""Command-line entrypoint."""
from __future__ import annotations

import argparse
import logging
from pathlib import Path

from rich.console import Console
from rich.logging import RichHandler
from rich.table import Table

from .config import ScraperConfig
from .fetcher import Fetcher
from .pipeline import ScrapePipeline
from .storage import save_csv, save_json

console = Console()


def _setup_logging() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(message)s",
        datefmt="[%X]",
        handlers=[RichHandler(console=console, rich_tracebacks=True)],
    )


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Production-grade book scraper (curl_cffi + pydantic)."
    )
    parser.add_argument("--pages", type=int, default=2, help="Listing pages to scrape.")
    parser.add_argument("--out", type=str, default="output", help="Output directory.")
    args = parser.parse_args()

    _setup_logging()
    config = ScraperConfig(max_pages=args.pages)
    fetcher = Fetcher(config)
    try:
        books = ScrapePipeline(fetcher, config).run()
    finally:
        fetcher.close()

    out_dir = Path(args.out)
    save_json(books, out_dir / "books.json")
    save_csv(books, out_dir / "books.csv")

    table = Table(title=f"Scraped {len(books)} books")
    table.add_column("Title", style="cyan", overflow="fold")
    table.add_column("Price", justify="right", style="green")
    table.add_column("Rating", justify="center", style="yellow")
    table.add_column("Category", style="magenta")
    for book in books[:10]:
        table.add_row(book.title, f"£{book.price:.2f}", "★" * book.rating, book.category)
    console.print(table)
    console.print(f"[bold green]✓ Saved to {out_dir}/books.json and books.csv[/]")


if __name__ == "__main__":
    main()
