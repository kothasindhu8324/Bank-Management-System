from sqlalchemy.orm import Session
from fastapi import HTTPException
from decimal import Decimal

from models import Account, Transaction


# Deposit money
def deposit_money(
    db: Session,
    account_id: int,
    user_id: int,
    amount: Decimal
):
    if amount <= 0:
        raise HTTPException(
            status_code=400,
            detail="Deposit amount must be greater than zero"
        )

    account = db.query(Account).filter(
        Account.id == account_id,
        Account.user_id == user_id
    ).with_for_update().first()

    if not account:
        raise HTTPException(
            status_code=404,
            detail="Account not found"
        )

    try:
        account.balance += amount

        transaction = Transaction(
            account_id=account.id,
            transaction_type="DEPOSIT",
            amount=amount
        )

        db.add(transaction)
        db.commit()
        db.refresh(account)

        return {
            "message": "Deposit successful",
            "account_number": account.account_number,
            "balance": account.balance
        }

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Deposit failed"
        )


# Withdraw money
def withdraw_money(
    db: Session,
    account_id: int,
    user_id: int,
    amount: Decimal
):
    if amount <= 0:
        raise HTTPException(
            status_code=400,
            detail="Withdrawal amount must be greater than zero"
        )

    account = db.query(Account).filter(
        Account.id == account_id,
        Account.user_id == user_id
    ).with_for_update().first()

    if not account:
        raise HTTPException(
            status_code=404,
            detail="Account not found"
        )

    if account.balance < amount:
        raise HTTPException(
            status_code=400,
            detail="Insufficient balance"
        )

    try:
        account.balance -= amount

        transaction = Transaction(
            account_id=account.id,
            transaction_type="WITHDRAWAL",
            amount=amount
        )

        db.add(transaction)
        db.commit()
        db.refresh(account)

        return {
            "message": "Withdrawal successful",
            "account_number": account.account_number,
            "balance": account.balance
        }

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Withdrawal failed"
        )


# Get transaction history
def get_transaction_history(
    db: Session,
    account_id: int,
    user_id: int
):
    account = db.query(Account).filter(
        Account.id == account_id,
        Account.user_id == user_id
    ).first()

    if not account:
        raise HTTPException(
            status_code=404,
            detail="Account not found"
        )

    transactions = db.query(Transaction).filter(
        Transaction.account_id == account_id
    ).order_by(Transaction.created_at.desc()).all()

    return transactions