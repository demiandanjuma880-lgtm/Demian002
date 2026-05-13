class Account:
    def __init__(self, owner, balance=0): #constructor, creates classes and class objects
        self.owner = owner
        self.__balance = balance #Encapsulation: Making balance private


    def deposit(self, amount):
        """Base withdraw method can be overwritten by the subclasses"""
        if amount > 0:
            self.__balance += amount
            print(f"Deposit of {amount} successfull. New balance is $:{self.__balance}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        """Base withdraw method can be overwritten by the polymorphism"""
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print(f"Withdraw $ {amount} . Remaining balance is $ {self.__balance}")
        else:
            print(f"Insufficient funds.")

    def get_balance(self):
        return self.__balance

    def set_balance(self, amount):
        self.__balance -= amount
        return self.get_balance()
