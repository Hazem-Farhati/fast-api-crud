from pydantic import BaseModel, Field
from typing import Optional

class ItemIn(BaseModel):
    name: str = Field(..., min_length=1)
    description: Optional[str] = None

class ItemOut(ItemIn):
    id: str
