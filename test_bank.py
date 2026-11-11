import pytest 
from bank import BankAccount

def test_initial_balance():

    account = BankAccount("Giorgi, 100.0")
    assert account.owner == "Giorgi"
    assert account.balance == 100.0

    default_account = BankAccount("Nino")
    assert default_account.balance == 0.0

def test_deposit_success():

    account = BankAccount("Giorgi", 100.0)
    new_balance = account.deposit(50.0)
    assert new_balance == 150.0
    assert account.balance == 150.0

def test_deposit_negative():

    account = BankAccount("Giorgi", 100.0)
    with pytest.raises(ValueError):
        account.deposit(-10.0)
    with pytest.raises(ValueError):
        account.deposit(0.0)

def test_withdraw_success():

    account = BankAccount("Giorgi", 200.0)
    new_balance = account.withdraw(50.0)
    assert new_balance == 150.0
    assert account.balance == 150.0

def test_withdraw_negative():

    account = BankAccount("Giorgi", 100.0)
    with pytest.raises(ValueError):
        account.withdraw(-20)
    with pytest.raises(ValueError):
        account.withdraw(0.0)