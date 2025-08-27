from typing import Optional
from pydantic import BaseModel, Field
import uuid

class Movie(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    title: str
    director: Optional[str] = None
    releaseYear: Optional[int] = None
    genre: Optional[str] = None
    rating: Optional[float] = Field(None, ge=1, le=10)

    class Config:
        schema_extra = {
            "example": {
                "title": "The Shawshank Redemption",
                "director": "Frank Darabont",
                "releaseYear": 1994,
                "genre": "Drama",
                "rating": 9.3
            }
        }