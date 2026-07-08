class account:
    def __init__(self,acc_no,acc_bal):
        self.acc_no = acc_no
        self.acc_bal = acc_bal
     

    def total_bal(self):
        return self.acc_bal



    def debit(self,amount):
        self.acc_bal -= amount
        print(f" rs {amount} was debited")
        print(f"toatl amount {self.total_bal()}")

    def credit(self,amount):
        self.acc_bal += amount
        print(f" rs {amount} has credited")
        print(f"toatl amount {self.total_bal()}")


acc1 = account(111,10000)
acc1.credit(1000)

del acc1

print(acc1.total_bal())