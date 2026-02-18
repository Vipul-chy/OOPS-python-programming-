class Bank_account():
    def __init__(self, account_number, owner_name, balance=0):
        self.account_number = account_number
        self.owner_name = owner_name
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposit {amount}. New balance: {self.balance}")
        else:
            print("Deposit amount must be positive")

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient balance")
        elif amount <= 0:
            print("Withdraw amount must be positive")
        else:
            self.balance -= amount
            print(f"Withdraw {amount}. New balance: {self.balance}")

    def check_balance(self):
        print(f"Current balance: {self.balance}")


acc1 = Bank_account(101, "John", 1000)
acc1.deposit(500)
acc1.withdraw(200)
acc1.check_balance()


