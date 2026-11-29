class bankaccount:
    def __init__(self,acc_no,balance):
        self.__acc_no=acc_no
        self.__balance=balance
    def check_balance(self):
        print(f"{self.__balance}")
    def deposit(self,amount):
        self.__balance+=amount
    def withdraw(self,amount):
        if self.__balance<amount:
            print("insufficient funds")
            return
        self.__balance-=amount
        print(f"withdraw successful - balance:{self.__balance}")
a=bankaccount(acc_no=123,balance=1000)
a.deposit(100)
a.check_balance()
