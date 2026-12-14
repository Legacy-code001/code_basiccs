import pytest

from connection_db.connection_db import ConnectionDB

@pytest.fixture
def db():
    db_instance = ConnectionDB()
    db_instance.get_connection()
    yield db_instance

    # db_instance.clear_customer()
    db_instance.close()

def test_insert_customers(db):
    db.insert_customers("virat@xyz.com", "Virat Kohli")
    customer = db.get_customer_byName("Virat Kohli")

    # assert customer is not None
    assert customer["name"] == "Virat Kohli"
    assert customer['email'] == "virat@xyz.com"

    

def test_get_all_customers(db):
    db.insert_customers("virat@xyz1.com", "Virat Kohli1")
    db.insert_customers("virat@xyz2.com", "Virat Kohli2")
    db.insert_customers("virat@xyz3.com", "Virat Kohli3")

    customers = db.get_all_customers()
    assert len(customers)  == 3






