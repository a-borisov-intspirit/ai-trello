from pydantic import BaseModel

class CardCreate(BaseModel):
    list_id: str
    title: str
    description: str | None = None

class CardUpdate(BaseModel):
    title: str | None = None
    description: str | None = None