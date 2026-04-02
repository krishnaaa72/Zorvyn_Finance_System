from pydantic import BaseModel
from datetime import date
from typing import Optional

class TransactionBase(BaseModel):
    amount: float
    type: str
    category: str
    description: Optional[str] = None
    # Yahan 'date' ko strictly date ya None allow karte hain
    date: Optional[date] = None

class TransactionCreate(TransactionBase):
    pass

class Transaction(TransactionBase):
    id: int
    # Date ko yahan bhi allow karna zaruri hai response ke liye
    date: Optional[date]

    class Config:
        from_attributes = True