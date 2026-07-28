from typing import Any

from pydantic import BaseModel


class Test(BaseModel):
    """Test model"""
    name: str
    #description: str | None = None
    #price: float
    #tax: float | None = None
    #tags: list[str] = []
