class bank:
    def __init__(self,ac_no,name,ac_type,balance):
        self.ac_no=ac_no;
        self.name=name;
        self.ac_type=ac_type;
        self.balance=balance;

    def deposite(self, amount):
        self.balance+=amount;
        print("amout deposited:",amount)
        print("current balance:",self.balance)

    def withdraw(self,amount):
        if amount<=self.balance:
            self.balance-=amount
            print("amount withdrawn:",amount)
            print("current balance:",self.balance)
        else:
            print("insufficient fund")

    def display(self):
        print("Account number:",self.ac_no)
        print("Name:",self.name)
        print("Account type:",self.ac_type)
        print("Balance:",self.balance)

b=bank(101,"arun","saving",5000)
b.display()
b.deposite(2000)
b.withdraw(1000)
