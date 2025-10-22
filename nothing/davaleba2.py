class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"deposit: {amount} ₾")

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient funds")
        else:
            self.balance -= amount
            print(f"taked out: {amount} ₾")

    def get_balance(self):
        print(f"going balance: {self.balance} ₾")


class SavingsAccount(BankAccount):
    def __init__(self, owner, balance=0, interest_rate=0.05):
        super().__init__(owner, balance)
        self.interest_rate = interest_rate

    def apply_interest(self):
        interest = self.balance * self.interest_rate
        self.balance += interest
        print(f"added procent: {interest} ₾")



book1 = Book("Python 101", "John Doe", 2020)
book2 = Book("Python 101", "John Doe", 2020)
book3 = Book("AI Basics", "Jane Smith", 2023)

lib = Library()
lib.add_book(book1)
lib.add_book(book2)
lib.add_book(book3)
lib.list_books()
lib.remove_book("AI Basics")
lib.list_books()

acc = BankAccount("Andria", 100)
acc.deposit(50)
acc.withdraw(30)
acc.get_balance()

sav = SavingsAccount("Andria", 200, 0.1)
sav.apply_interest()
sav.get_balance()