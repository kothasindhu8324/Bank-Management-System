from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db
from models import User
from schemas import MoneyRequest, TransactionResponse
from services.transaction_service import (
    deposit_money,
    withdraw_money,
    get_transaction_history
)
from routers.auth import get_current_user

router = APIRouter(
    prefix="/transactions",
    tags=["Transactions"]
)


# Deposit API
@router.post("/deposit")
def deposit(
    account_id: int,
    request: MoneyRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return deposit_money(
        db,
        account_id,
        current_user.id,
        request.amount
    )


# Withdrawal API
@router.post("/withdraw")
def withdraw(
    account_id: int,
    request: MoneyRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return withdraw_money(
        db,
        account_id,
        current_user.id,
        request.amount
    )


# Transaction history API
@router.get(
    "/{account_id}",
    response_model=list[TransactionResponse]
)
def transaction_history(
    account_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return get_transaction_history(
        db,
        account_id,
        current_user.id
    )