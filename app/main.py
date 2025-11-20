from fastapi import FastAPI, Depends, HTTPException, Header, Path
from sqlalchemy.orm import Session
from typing import List
from . import models, schemas, crud
from .database import Base, engine, SessionLocal

# Create DB tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Accounts Manager API")

# DB Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Auth Dependency
def get_current_user(token: str = Header(...), db: Session = Depends(get_db)):
    user = crud.get_user_by_token(db, token)
    if not user:
        raise HTTPException(status_code=401, detail="Invalid or expired token")
    return user

# --------------------------
# User Routes
# --------------------------

@app.post("/register", response_model=schemas.UserOut)
def register(user: schemas.UserCreate, db: Session = Depends(get_db)):
    if crud.get_user_by_email(db, user.email):
        raise HTTPException(status_code=400, detail="Email already registered")
    return crud.create_user(db, user)

@app.post("/login", response_model=schemas.TokenResponse)
def login(user: schemas.UserLogin, db: Session = Depends(get_db)):
    db_user = crud.authenticate_user(db, user.email, user.password)
    if not db_user:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return {"token": db_user.token}

@app.post("/logout")
def logout(current_user: models.User = Depends(get_current_user), db: Session = Depends(get_db)):
    crud.logout_user(db, current_user)
    return {"detail": "Logged out successfully"}

# User CRUD
@app.get("/users", response_model=List[schemas.UserOut])
def get_users(db: Session = Depends(get_db)):
    return crud.get_all_users(db)

@app.get("/users/{user_id}", response_model=schemas.UserOut)
def get_user(user_id: int = Path(..., gt=0), db: Session = Depends(get_db)):
    user = crud.get_user_by_id(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@app.put("/users/{user_id}", response_model=schemas.UserOut)
def update_user(user_id: int, updated_user: schemas.UserUpdate, db: Session = Depends(get_db)):
    user = crud.update_user(db, user_id, updated_user)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@app.delete("/users/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    if not crud.delete_user(db, user_id):
        raise HTTPException(status_code=404, detail="User not found")
    return {"detail": "User deleted successfully"}

# --------------------------
# Transaction Routes
# --------------------------

@app.post("/transactions", response_model=schemas.TransactionOut)
def add_transaction(transaction: schemas.TransactionCreate, current_user: models.User = Depends(get_current_user), db: Session = Depends(get_db)):
    return crud.create_transaction(db, current_user, transaction)

@app.get("/transactions", response_model=List[schemas.TransactionOut])
def list_transactions(current_user: models.User = Depends(get_current_user), db: Session = Depends(get_db)):
    return crud.get_transactions(db, current_user)

@app.get("/transactions/{transaction_id}", response_model=schemas.TransactionOut)
def get_transaction(transaction_id: int = Path(..., gt=0), db: Session = Depends(get_db)):
    transaction = crud.get_transaction_by_id(db, transaction_id)
    if not transaction:
        raise HTTPException(status_code=404, detail="Transaction not found")
    return transaction

@app.put("/transactions/{transaction_id}", response_model=schemas.TransactionOut)
def update_transaction(transaction_id: int, updated_transaction: schemas.TransactionUpdate, db: Session = Depends(get_db)):
    transaction = crud.update_transaction(db, transaction_id, updated_transaction)
    if not transaction:
        raise HTTPException(status_code=404, detail="Transaction not found")
    return transaction

@app.delete("/transactions/{transaction_id}")
def delete_transaction(transaction_id: int, db: Session = Depends(get_db)):
    if not crud.delete_transaction(db, transaction_id):
        raise HTTPException(status_code=404, detail="Transaction not found")
    return {"detail": "Transaction deleted successfully"}

# --------------------------
# Reminder Routes
# --------------------------

@app.post("/reminders", response_model=schemas.ReminderOut)
def add_reminder(reminder: schemas.ReminderCreate, current_user: models.User = Depends(get_current_user), db: Session = Depends(get_db)):
    return crud.create_reminder(db, current_user, reminder)

@app.get("/reminders", response_model=List[schemas.ReminderOut])
def list_reminders(current_user: models.User = Depends(get_current_user), db: Session = Depends(get_db)):
    return crud.get_reminders(db, current_user)

@app.get("/reminders/{reminder_id}", response_model=schemas.ReminderOut)
def get_reminder(reminder_id: int = Path(..., gt=0), db: Session = Depends(get_db)):
    reminder = crud.get_reminder_by_id(db, reminder_id)
    if not reminder:
        raise HTTPException(status_code=404, detail="Reminder not found")
    return reminder

@app.put("/reminders/{reminder_id}", response_model=schemas.ReminderOut)
def update_reminder(reminder_id: int, updated_reminder: schemas.ReminderUpdate, db: Session = Depends(get_db)):
    reminder = crud.update_reminder(db, reminder_id, updated_reminder)
    if not reminder:
        raise HTTPException(status_code=404, detail="Reminder not found")
    return reminder

@app.delete("/reminders/{reminder_id}")
def delete_reminder(reminder_id: int, db: Session = Depends(get_db)):
    if not crud.delete_reminder(db, reminder_id):
        raise HTTPException(status_code=404, detail="Reminder not found")
    return {"detail": "Reminder deleted successfully"}
