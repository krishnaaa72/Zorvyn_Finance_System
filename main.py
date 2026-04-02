from fastapi import FastAPI, Depends, HTTPException, Header
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List, Optional
import models, schemas
from database import SessionLocal, engine

# Ye line database tables banane ke liye hai
models.Base.metadata.create_all(bind=engine)

# YE HAI WO 'app' JO UVICORN DHUND RAHA HAI
app = FastAPI(title="Zorvyn Finance System - Krishna Yadav")

# Database session handle karne ki dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# --- ROUTES ---

@app.get("/")
def home():
    return {"message": "Zorvyn Finance API is Live!", "docs": "/docs"}

# 1. Transaction add karne ka route
@app.post("/transactions/", response_model=schemas.Transaction)
def create_transaction(
    transaction: schemas.TransactionCreate, 
    db: Session = Depends(get_db),
    user_role: str = Header(..., alias="user-role")
):
    if user_role not in ["Admin", "Analyst"]:
        raise HTTPException(status_code=403, detail="Only Admin or Analyst can add records.")
    
    data = transaction.model_dump() if hasattr(transaction, 'model_dump') else transaction.dict()
    db_transaction = models.Transaction(**data)
    db.add(db_transaction)
    db.commit()
    db.refresh(db_transaction)
    return db_transaction

# 2. Saare Transactions dekhne ka route
@app.get("/transactions/", response_model=List[schemas.Transaction])
def get_transactions(
    category: Optional[str] = None, 
    transaction_type: Optional[str] = None, 
    db: Session = Depends(get_db)
):
    query = db.query(models.Transaction)
    if category:
        query = query.filter(models.Transaction.category == category)
    if transaction_type:
        query = query.filter(models.Transaction.type == transaction_type)
    return query.all()

# 3. Summary nikalne ka route
@app.get("/summary/")
def get_financial_summary(db: Session = Depends(get_db)):
    income = db.query(func.sum(models.Transaction.amount)).filter(models.Transaction.type == "Income").scalar() or 0
    expense = db.query(func.sum(models.Transaction.amount)).filter(models.Transaction.type == "Expense").scalar() or 0
    return {
        "total_income": income,
        "total_expense": expense,
        "current_balance": income - expense
    }