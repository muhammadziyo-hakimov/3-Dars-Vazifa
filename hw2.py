class BankAccount:
    def __init__(self, balans):
        self.balans = balans

    def deposit(self, m):
        self.balans += m

    def withdraw(self, m):
        if m <= self.balans:
            self.balans -= m
        else:
            print("Balans yetarli emas")

    def get_balance(self):
        return self.balans

acc = BankAccount(100)
acc.deposit(50)
acc.withdraw(30)
print(acc.get_balance())