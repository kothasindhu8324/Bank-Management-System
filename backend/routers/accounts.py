from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db
from models import User
from schemas import AccountResponse
from services.account_service import (
    create_account,
    get_account,
    get_balance
)
from routers.auth import get_current_user

router = APIRouter(
    prefix="/accounts",
    tags=["Bank Accounts"]
)


# Create bank account
@router.post("/", response_model=AccountResponse)
def create_bank_account(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return create_account(db, current_user.id)


# Get account details
@router.get("/{account_id}", response_model=AccountResponse)
def account_details(
    account_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return get_account(db, account_id, current_user.id)


# Check account balance
@router.get("/{account_id}/balance")
def balance_enquiry(
    account_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return get_balance(db, account_id, current_user.id)