import mysql.connector
from contextlib import contextmanager

@contextmanager
def get_db_cursor(commit=False):
    connection = mysql.connector.connect(
        host=" localhost",
        user="root",
        password="@LEGolamide001",
        database="expense_manager"
        )

    if connection.is_connected():
        print("connection success")
    else:
        print("connection failed")
    
    cursor = connection.cursor(dictionary=True)
    
    yield cursor

    if commit:
        connection.commit()
    
    cursor.close()
    connection.close()


# use cursor to run query with our connection

def get_all_expenses():
    # cursor, connection = get_db_cursor()
    with get_db_cursor() as cursor:
        # cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM expenses")
        expenses = cursor.fetchall()

        for each in expenses:
            print(each)

if __name__ == "__main__":
    get_all_expenses()


def get_expenses_bydate(expense_date):
    # cursor, connection = get_db_cursor()
    with get_db_cursor() as cursor:
        # cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM expenses WHERE expense_date = %s", (expense_date,))

        expenses = cursor.fetchall()

        for each in expenses:
            print(each)

    # cursor.close()
    # connection.close()

def insert_expense_data(expense_date, amount, category, notes):
    with get_db_cursor(commit=True) as cursor:
        cursor.execute("INSERT INTO expenses (expense_date, amount, category, notes) VALUES (%s, %s, %s, %s)", (expense_date, amount, category, notes))

def delete_expenses_for_date(expense_date):
    with get_db_cursor(commit=True) as cursor:
        cursor.execute("DELETE FROM expenses WHERE expense_date=%s",(expense_date,))



if __name__ == "__main__":
    get_all_expenses()
    insert_expense_data("2024-09-20", "400", "Food", "rice")
    print("checking insertion")
    get_expenses_bydate("2024-09-20")
    print("deleted")
    delete_expenses_for_date("2024-09-20")
    print("no creation after delection")
    get_expenses_bydate("2024-09-20")

