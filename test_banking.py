
import pytest
from banking import BankAccount


def test_deposit():
    account = BankAccount(1000)
    account.deposit(500)
    assert account.balance == 1500


def test_withdraw():
    account = BankAccount(2000)
    account.withdraw(500)
    assert account.balance == 1500


def test_insufficient_balance():
    account = BankAccount(1000)

    with pytest.raises(ValueError, match="Insufficient balance"):
        account.withdraw(1500)


def test_invalid_deposit():
    account = BankAccount(1000)

    with pytest.raises(ValueError, match="Deposit amount must be positive"):
        account.deposit(-100)
