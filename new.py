class BankAccount:
    def __init__(self, account_holder, balance=0):
        self.account_holder = account_holder
        self.balance = balance
        self.transactions = []

    def show_account_holder(self):
        print(f"Account Holder: {self.account_holder}")

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            self.transactions.append(f"Deposited ₹{amount}")
            print(f"₹{amount} deposited successfully.")
        else:
            print("Invalid deposit amount.")

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient balance.")
        elif amount <= 0:
            print("Invalid withdrawal amount.")
        else:
            self.balance -= amount
            self.transactions.append(f"Withdrew ₹{amount}")
            print(f"₹{amount} withdrawn successfully.")

    def show_balance(self):
        print(f"Current Balance: ₹{self.balance}")

    def show_transactions(self):
        print("\nTransaction History")
        print("-------------------")

        if not self.transactions:
            print("No transactions found.")
        else:
            for transaction in self.transactions:
                print(transaction)


account = BankAccount("Dena", 1000)

account.show_balance()

account.deposit(500)
account.withdraw(300)
account.deposit(200)

account.show_balance()
account.show_transactions()
account.show_account_holder()