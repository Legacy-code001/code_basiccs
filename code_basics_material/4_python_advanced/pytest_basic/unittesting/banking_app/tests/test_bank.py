import pytest

from src.bank import Account

def test_account_identity():
    id_account = Account("mueez", 1000)
    assert id_account.owner == "mueez"
    assert id_account.balance == 1000


def test_deposite():
    account_details = Account("mueez", 1000)

    with pytest.raises(ValueError):
        account_details.deposit(-500)
        account_details.deposit(0)
    account_details.deposit(1000)
    account_details.deposit(5000)
    account_details.deposit(2000)
    assert account_details.balance == 9000

@pytest.mark.skip("i'm skipping this because i have provide a better deposite test")
def test_deposite():
    account_details = Account("mueez", 1000)

    with pytest.raises(ValueError):
        account_details.deposit(-500)
        account_details.deposit(0)
    assert account_details.deposit(1000) == 2000
    assert account_details.balance == 2000

def test_withdraw():
    account_details = Account("mueez", 5000)

    with pytest.raises(ValueError):
        account_details.withdraw(7000)
        
    with pytest.raises(ValueError):
        account_details.withdraw(-4000)
    assert account_details.withdraw(3000) == 2000
    assert account_details.balance == 2000
