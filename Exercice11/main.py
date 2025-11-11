class BankAccount:
    def __init__(self, account_holder: str, balance: float) -> None:
        self.account_holder = account_holder
        self.balance = balance

    def deposit(self, amount: float):
        if amount > 0:
            self.balance += amount
        else:
            print("Amount to deposit must be positive.")

    def withdraw(self, amount: float):
        if self.balance - amount > 0:
            self.balance -= amount
        else:
            print(f"Not enough funds to withdraw {amount}£.")

    def display_balance(self):
        print(f"{self.account_holder}'s balance: {self.balance}£")


acc = BankAccount("this dude", 64)
acc.display_balance()
acc.deposit(25)
acc.display_balance()
acc.withdraw(200)
acc.withdraw(20)
acc.display_balance()
