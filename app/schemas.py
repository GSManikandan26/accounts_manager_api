from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime

# --------------------------
# User Schemas
# --------------------------

class UserCreate(BaseModel):
    full_name: str
    email: EmailStr
    password: str

class UserOut(BaseModel):
    id: int
    full_name: str
    email: EmailStr

    class Config:
        orm_mode = True

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class TokenResponse(BaseModel):
    token: str

class UserUpdate(BaseModel):
    full_name: Optional[str]
    email: Optional[EmailStr]
    password: Optional[str]

# --------------------------
# Transaction Schemas
# --------------------------

class TransactionCreate(BaseModel):
    amount: float
    type: str
    description: Optional[str] = None
    date: Optional[datetime] = None

class TransactionOut(BaseModel):
    id: int
    amount: float
    type: str
    description: Optional[str]
    date: datetime
    balance: float

    class Config:
        orm_mode = True

class TransactionUpdate(BaseModel):
    amount: Optional[float]
    type: Optional[str]
    description: Optional[str]
    date: Optional[datetime]

# --------------------------
# Reminder Schemas
# --------------------------

class ReminderCreate(BaseModel):
    title: str
    description: Optional[str] = None
    date_time: datetime

class ReminderOut(BaseModel):
    id: int
    title: str
    description: Optional[str]
    date_time: datetime

    class Config:
        orm_mode = True

class ReminderUpdate(BaseModel):
    title: Optional[str]
    description: Optional[str]
    date_time: Optional[datetime]
