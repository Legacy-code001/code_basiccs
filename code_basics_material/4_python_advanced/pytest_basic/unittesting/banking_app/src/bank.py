class Account:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("deposite only positive amount")
        self.balance += amount
        return self.balance
    def withdraw(self, amount):
        if amount > self.balance or amount <= 0:
            raise ValueError("insuficient balance")
        self.balance -= amount
        return self.balance
    def get_balance(self):
        return self.balance
    
