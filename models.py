from sqlalchemy import Column, Integer, String, Float, Date
from database import Base
import datetime

class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, index=True)
    amount = Column(Float, nullable=False)
    type = Column(String)  # Income ya Expense
    category = Column(String) # Food, Salary, Rent, etc.
    date = Column(Date, default=datetime.date.today)
    description = Column(String, nullable=True)

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True)
    role = Column(String)  # Admin, Analyst, Viewer