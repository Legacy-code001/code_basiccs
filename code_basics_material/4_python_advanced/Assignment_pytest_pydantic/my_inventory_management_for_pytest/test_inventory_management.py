import pytest
from inventory_management import Inventory

def test_add_stock():
    inv = Inventory()
    inv.add_stock("pen", 8)
    assert inv.stock["pen"] == 8
    inv.add_stock("book", 5)
    assert inv.stock["book"] == 5


def test_remove_stock():
    inv = Inventory()
    inv.add_stock("pen", 8)
    inv.remove_stock("pen", 2)
    assert inv.stock["pen"] == 6
    inv.add_stock("book", 5)
    inv.remove_stock("book", 2)
    assert inv.stock["book"] == 3
    with pytest.raises(ValueError):
        inv.remove_stock("book", 4)

def test_check_availabilit():
    inv = Inventory()
    inv.add_stock("book", 10)
    assert inv.check_availability("book", 5) is True
    assert inv.check_availability("book", 12) is False
































































































































































