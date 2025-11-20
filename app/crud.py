from sqlalchemy.orm import Session
from . import models, schemas, utils
from datetime import datetime

# --------------------------
# User Operations
# --------------------------

def create_user(db: Session, user: schemas.UserCreate):
    hashed_password = utils.hash_password(user.password)
    db_user = models.User(full_name=user.full_name, email=user.email, password=hashed_password)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def get_user_by_email(db: Session, email: str):
    return db.query(models.User).filter(models.User.email == email).first()

def get_user_by_id(db: Session, user_id: int):
    return db.query(models.User).filter(models.User.id == user_id).first()

def get_all_users(db: Session):
    return db.query(models.User).all()

def update_user(db: Session, user_id: int, updated_user: schemas.UserUpdate):
    user = get_user_by_id(db, user_id)
    if not user:
        return None
    if updated_user.full_name:
        user.full_name = updated_user.full_name
    if updated_user.email:
        user.email = updated_user.email
    if updated_user.password:
        user.password = utils.hash_password(updated_user.password)
    db.commit()
    db.refresh(user)
    return user

def delete_user(db: Session, user_id: int):
    user = get_user_by_id(db, user_id)
    if not user:
        return False
    db.delete(user)
    db.commit()
    return True

def authenticate_user(db: Session, email: str, password: str):
    user = get_user_by_email(db, email)
    if not user or not utils.verify_password(password, user.password):
        return None
    user.token = utils.create_token()
    db.commit()
    db.refresh(user)
    return user

def get_user_by_token(db: Session, token: str):
    return db.query(models.User).filter(models.User.token == token).first()

def logout_user(db: Session, user: models.User):
    user.token = None
    db.commit()
    return True

# --------------------------
# Transaction Operations
# --------------------------

def create_transaction(db: Session, user: models.User, transaction: schemas.TransactionCreate):
    last_transaction = (
        db.query(models.Transaction)
        .filter(models.Transaction.user_id == user.id)
        .order_by(models.Transaction.date.desc())
        .first()
    )
    previous_balance = last_transaction.balance if last_transaction else 0.0
    new_balance = previous_balance - transaction.amount if transaction.type.lower() == "debit" else previous_balance + transaction.amount

    db_transaction = models.Transaction(
        user_id=user.id,
        amount=transaction.amount,
        type=transaction.type.lower(),
        description=transaction.description,
        date=transaction.date or datetime.utcnow(),
        balance=new_balance
    )
    db.add(db_transaction)
    db.commit()
    db.refresh(db_transaction)
    return db_transaction

def get_transactions(db: Session, user: models.User):
    return db.query(models.Transaction).filter(models.Transaction.user_id == user.id).order_by(models.Transaction.date.desc()).all()

def get_transaction_by_id(db: Session, transaction_id: int):
    return db.query(models.Transaction).filter(models.Transaction.id == transaction_id).first()

def update_transaction(db: Session, transaction_id: int, updated_transaction: schemas.TransactionUpdate):
    transaction = get_transaction_by_id(db, transaction_id)
    if not transaction:
        return None
    if updated_transaction.amount:
        transaction.amount = updated_transaction.amount
    if updated_transaction.type:
        transaction.type = updated_transaction.type.lower()
    if updated_transaction.description:
        transaction.description = updated_transaction.description
    if updated_transaction.date:
        transaction.date = updated_transaction.date
    db.commit()
    db.refresh(transaction)
    return transaction

def delete_transaction(db: Session, transaction_id: int):
    transaction = get_transaction_by_id(db, transaction_id)
    if not transaction:
        return False
    db.delete(transaction)
    db.commit()
    return True

# --------------------------
# Reminder Operations
# --------------------------

def create_reminder(db: Session, user: models.User, reminder: schemas.ReminderCreate):
    db_reminder = models.Reminder(user_id=user.id, title=reminder.title, description=reminder.description, date_time=reminder.date_time)
    db.add(db_reminder)
    db.commit()
    db.refresh(db_reminder)
    return db_reminder

def get_reminders(db: Session, user: models.User):
    return db.query(models.Reminder).filter(models.Reminder.user_id == user.id).order_by(models.Reminder.date_time.asc()).all()

def get_reminder_by_id(db: Session, reminder_id: int):
    return db.query(models.Reminder).filter(models.Reminder.id == reminder_id).first()

def update_reminder(db: Session, reminder_id: int, updated_reminder: schemas.ReminderUpdate):
    reminder = get_reminder_by_id(db, reminder_id)
    if not reminder:
        return None
    if updated_reminder.title:
        reminder.title = updated_reminder.title
    if updated_reminder.description:
        reminder.description = updated_reminder.description
    if updated_reminder.date_time:
        reminder.date_time = updated_reminder.date_time
    db.commit()
    db.refresh(reminder)
    return reminder

def delete_reminder(db: Session, reminder_id: int):
    reminder = get_reminder_by_id(db, reminder_id)
    if not reminder:
        return False
    db.delete(reminder)
    db.commit()
    return T
