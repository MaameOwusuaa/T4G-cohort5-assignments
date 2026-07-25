

class BankAccount:
    def __init__(self, account_holder, starting_balance):
        self.account_holder = account_holder
        self.balance = starting_balance

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit failed: Amount must be greater than zero.")
            return

        self.balance += amount
        print(f"Successfully deposited GHS {amount:.2f}.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal failed: Amount must be greater than zero.")
            return

        if amount > self.balance:
            print("Withdrawal failed: Insufficient funds.")
            return

        self.balance -= amount
        print(f"Successfully withdrew GHS {amount:.2f}.")

    def get_balance(self):
        return self.balance

    def __str__(self):
        return f"Account[{self.account_holder}] | Balance: GHS {self.balance:.2f}"



# Demonstration
account1 = BankAccount("Maame Yaa", 500.00)
account2 = BankAccount("Rosebud Awuah", 1000.00)

# transactions
account1.deposit(250)
account1.withdraw(100)
account2.deposit(250)
account2.withdraw(300)



# Printing
print("\nAccount Details:")
print(account1)
print(account2)

# Failed Withdrawal
print("\nAttempting an invalid withdrawal...")
account1.withdraw(1000)  

print("\nAttempting an invalid withdrawal...")
account2.withdraw(2000)

# Balances
print("\nFinal Account Details:")
print(account1)
print(account2)