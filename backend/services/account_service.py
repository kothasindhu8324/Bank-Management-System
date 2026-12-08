from sqlalchemy.orm import Session
from fastapi import HTTPException
import secrets

from models import Account, User


# Generate a unique 12-digit account number
def generate_account_number(db: Session):
    while True:
        account_number = str(secrets.randbelow(900000000000) + 100000000000)

        existing_account = db.query(Account).filter(
            Account.account_number == account_number
        ).first()

        if not existing_account:
            return account_number


# Create a bank account
def create_account(db: Session, user_id: int):

    user = db.query(User).filter(
        User.id == user_id
    ).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    new_account = Account(
        account_number=generate_account_number(db),
        balance=0.00,
        user_id=user_id
    )

    db.add(new_account)
    db.commit()
    db.refresh(new_account)

    return new_account


# Get account details
def get_account(db: Session, account_id: int, user_id: int):

    account = db.query(Account).filter(
        Account.id == account_id,
        Account.user_id == user_id
    ).first()

    if not account:
        raise HTTPException(
            status_code=404,
            detail="Account not found"
        )

    return account


# Check account balance
def get_balance(db: Session, account_id: int, user_id: int):

    account = get_account(db, account_id, user_id)

    return {
        "account_number": account.account_number,
        "balance": account.balance
    }