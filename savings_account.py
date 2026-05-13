from Account import Account

class Savings(Account):
    def __init__(self, owner, balance=0, interest_rate=0.02, withdraw_limit= 100):
        super().__init__(owner, balance)
        self.interest_rate = interest_rate
        self.withdraw_limit = withdraw_limit


    def apply_interest(self):
        interest =self.get_balance() * self.interest_rate
        self.deposit(interest)
        print(f"Interest of ${interest} applied. New balance is $ {self.get_balance()}")

    def withdraw(self, amount):
      if amount < self.withdraw_limit:
        if 100 < amount <= self.__balance:
            print(f"Withdraw of ${amount} Remaining balance is $ {self.get_balance()}")
        else:
            print("Insufficient funds.")

    def apply_interest(self):
        interest = self.get_balance() * self.interest_rate
        self.deposit(interest)
        print(f"Interest of{interest} applied. New balance: {self.get_balance()}")


print("---Savings Account---")
savings = Savings("Demian",100)
print(f"Initial balance: {savings.get_balance()}")
savings.deposit(50)
savings.withdraw(10)
savings.apply_interest()

