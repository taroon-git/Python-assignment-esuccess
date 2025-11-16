# Q3. OOP – Bank Account

# Create a class BankAccount with:

# •Attributes: account_number, name, balance (default = 0)

# •Methods:
# •deposit(amount): adds to balance
# •withdraw(amount): deducts if balance is sufficient; if not, it should not deduct
# and indicate failure (e.g., by returning False or printing a message).
# •
# get_balance(): returns balance
# Then, create two accounts and perform transactions to demonstrate the functionality.


class BankAccount:
    def __init__(self, account_number, name, balance=0):
        self.account_number = account_number
        self.name= name
        self.balance = balance

    def deposit(self,amount):
        self.balance += amount
        print(f"{amount} deposited. New balance is: {self.balance}")



    def withdraw(self,amount):
        if amount > self.balance:
            print("Insufficient balance.")
            return False
        else:
            self.balance -= amount
            print(f"{amount} withdrawn")
            return True
        
    
    def get_balance(self):
        return self.balance
    

acc1 = BankAccount("101","Tarun",1000)
acc2 = BankAccount("102","Ravi", 2000)


acc1.deposit(500)
acc1.withdraw(300)
print("Account 1 Balance: ", acc1.get_balance())

    
acc2.withdraw(2500)
acc2.deposit(1000)
print("Account 2 balance:", acc2.get_balance)