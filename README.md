# scraper-py — Production-grade Python scraper

A clean, layered scraper that demonstrates **anti-bot resilience** and
**data quality**, not a throwaway script.

## Highlights
- 🛡️ **Anti-bot**: `curl_cffi` with Chrome TLS impersonation (defeats TLS-fingerprint blocks).
- 🔁 **Resilient**: exponential backoff + retry (`tenacity`), polite rate-limiting.
- ✅ **Typed & validated**: every record validated by `pydantic`.
- 📦 **Clean output**: JSON **and** CSV.
- 🧪 **Tested**: `pytest` unit tests for parsing and storage.
- 🐳 **Dockerized**: reproducible runs.

## Architecture
```
config → fetcher → parser → pipeline → storage → cli
```
Each module has a single responsibility (SRP). The `Fetcher` hides all HTTP /
anti-bot concerns behind a tiny interface, so the pipeline stays pure logic.

## Usage
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

python -m src.cli --pages 3 --out output
# -> output/books.json  +  output/books.csv

pytest
```

## Docker
```bash
docker build -t scraper-py .
docker run --rm -v "$PWD/output:/app/output" scraper-py --pages 3
```
