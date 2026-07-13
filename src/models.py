"""Domain models with validation."""
from __future__ import annotations

from datetime import datetime, timezone

from pydantic import BaseModel, Field


class Book(BaseModel):
    """A single validated book record — the shared output schema."""

    title: str = Field(min_length=1)
    price: float = Field(ge=0)
    currency: str = "GBP"
    rating: int = Field(ge=0, le=5)
    availability: str
    category: str
    url: str
    image_url: str
    scraped_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )
