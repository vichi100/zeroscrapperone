from pydantic import BaseModel

class ScrapeRequest(BaseModel):
    city: str = "Mumbai"
    locality: str = "Khar West"
    headless: bool = True

target_schema = {
    "type": "object",
    "properties": {
        "title": {"type": "string"},
        "price": {"type": "number"},
        "bhk": {"type": "integer"},
        "area": {"type": "string"},
        "is_verified": {"type": "boolean"}
    },
    "required": ["title", "price", "bhk", "area"]
}
