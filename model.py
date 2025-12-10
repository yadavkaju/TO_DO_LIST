from pydantic import BaseModel
from typing import Optional
from datetime import date

class Task(BaseModel):
    Title :str
    Description : Optional[str] = None
    Status : str = "Pending"
    due_date : Optional[date] = None
