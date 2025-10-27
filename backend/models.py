from pydantic import BaseModel
from typing import Optional

class TaskIn(BaseModel):
    title: str

class TaskPatch(BaseModel):
    title: Optional[str] = None
    done: Optional[bool] = None

class Task(BaseModel):
    id: int
    title: str
    done: bool
