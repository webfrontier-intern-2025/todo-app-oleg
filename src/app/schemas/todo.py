from datetime import datetime
from typing import Optional
from pydantic import BaseModel


class TodoBase(BaseModel):
    content: str
    deadline: Optional[datetime] = None
    completed: bool = False


class TodoCreate(BaseModel):
    content: str
    deadline: Optional[datetime] = None


class TodoUpdate(BaseModel):
    content: Optional[str] = None
    completed: Optional[bool] = None
    deadline: Optional[datetime] = None


class TodoRead(TodoBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
