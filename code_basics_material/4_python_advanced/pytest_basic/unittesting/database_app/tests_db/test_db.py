import pytest

from connection_db.connection_db import ConnectionDB

def test_get_connection():
    myconnection = ConnectionDB()
    assert myconnection.get_connection() == "connection activated"
    # assert myconnection.get_connection() == "Connected to the database."

def test_insert_customer():
    myconnection = ConnectionDB()
    insert_customer = myconnection.insert_customers("malik@gmail.com", "malik")
    

    assert insert_customer == [{
        "id": 1,
        "email": "malik@gmail.com",
        "name": "malik"
    }]

def test_get_all_customers():
    myconnection = ConnectionDB()
    myconnection.insert_customers("malik@gmail.com", "malik")
    myconnection.insert_customers("mueez@gmail.com", "mueez")
    myconnection.insert_customers("Habeeb@gmail.com", "Habeeb")

    assert myconnection.get_all_customers() == [{
        "id": 1,
        "email": "malik@gmail.com",
        "name": "malik"
    },{
        "id": 2,
        "email": "mueez@gmail.com",
        "name": "mueez"
    },
    {
        "id": 3,
        "email": "Habeeb@gmail.com",
        "name": "Habeeb"
    }
    ]

def test_get_customers_byName():
    myconnection = ConnectionDB()
    myconnection.insert_customers("malik@gmail.com", "malik")
    myconnection.insert_customers("mueez@gmail.com", "mueez")
    myconnection.insert_customers("Habeeb@gmail.com", "Habeeb")

    assert myconnection.get_customer_byName("Habeeb") == {
        "id": 3,
        "email": "Habeeb@gmail.com",
        "name": "Habeeb"
    }
def test_clear_customer():
    myconnection = ConnectionDB()
    assert myconnection.get_all_customers() == []
def test_close():
    myconnection = ConnectionDB()
    assert myconnection.close() == None 


# def test_insert_customer():
#     db = CustomersDB()
#     db.connect()

#     db.insert_customer("Virat Kohli", "virat@xyz.com")
#     customer = db.get_customer_by_name("Virat Kohli")
#     assert customer is not None
#     assert customer['name'] == "Virat Kohli"
#     assert customer['email'] == "virat@xyz.com"

#     db.close()

# def test_get_all_customers():
#     # set up
#     db = CustomersDB()
#     db.connect()

#     db.insert_customer("Virat Kohli", "virat@xyz.com")
#     db.insert_customer("Taylor Swift", "taylor@xyz.com")

#     customers = db.get_all_customers()
#     assert len(customers) == 2

# # tear down
#     db.clear()
#     db.close()