class ConnectionDB:
    def __init__(self):
        self.customers = []
        self.next_id = 1
        self.connection = None
    def get_connection(self):
        """Simulate connecting to a database."""
        self.connection = "connection activated"
        print("Connected to the database.")
        return self.connection
        
    def insert_customers(self, email, name):
        """Insert a new customer into the list."""
        customer = {
            "id": self.next_id,
            "name": name,
            "email": email,
        }
        self.customers.append(customer)
        self.next_id += 1
        return self.customers
    def get_all_customers(self):
        """Retrieve all customers from the list."""
        return self.customers
    def get_customer_byName(self, name):
        """Retrieve a customer by name."""
        for customer in self.customers:
            if customer["name"] == name:
                return customer
        return None
    def clear_customer(self):
        """Clear all customers (reset the database)."""
        self.customers = []
        self.next_id = 1
    def close(self):
        """simulate closing the db connction"""
        self.connection = None
        print("Database connection closed.")
    

