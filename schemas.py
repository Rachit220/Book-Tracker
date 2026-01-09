from pydantic import BaseModel, Field
from datetime import datetime

class BookCreate(BaseModel):
    id: int = Field(..., gt=0)
    title: str
    author: str 
    status: str = "planned"
    user_id: int = 1

class BookResponse(BookCreate):
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
