from pydantic import BaseModel, Field
from decimal import Decimal
from datetime import datetime


# Registration request
class UserCreate(BaseModel):
    name: str
    email: str
    password: str = Field(min_length=8)


# Login request
class UserLogin(BaseModel):
    email: str
    password: str


# User response
class UserResponse(BaseModel):
    id: int
    name: str
    email: str

    class Config:
        from_attributes = True


# Account response
class AccountResponse(BaseModel):
    id: int
    account_number: str
    balance: Decimal
    user_id: int

    class Config:
        from_attributes = True


# Deposit and withdrawal request
class MoneyRequest(BaseModel):
    amount: Decimal = Field(gt=0, max_digits=12, decimal_places=2)


# Transaction response
class TransactionResponse(BaseModel):
    id: int
    account_id: int
    transaction_type: str
    amount: Decimal
    created_at: datetime

    class Config:
        from_attributes = True