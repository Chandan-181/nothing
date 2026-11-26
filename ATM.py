users={"chandan":{"password":"chan","balance":10000000000},
       "user1":{"password":"pass1","balance":10000},
       "user2":{"password":"pass2","balance":20000}}
class ATM:
    def __init__(self,balance,users):
        self.balance=balance
        self.users=users
    def user_login(self):
            username=input("enter your username:")
            password=input("enter your password:")
            if username in self.users and self.users[username]["password"]==password:
                print("login successfull")        
            else:
                print("invalid username or password")
    def check_balance(self):
        print(self.balance)
    def withdraw(self,withdraw_amount):
        if withdraw_amount>self.balance:
            print("insufficient amount")
        else:
            self.balance=self.balance-withdraw_amount
            print("withdrawal successful")
print("user login")
while True:
    print("welcome to the ATM")
    print("1.check balance")
    print("2.withdraw")
    choice=int(input("enter your choice:"))
    if choice==1:
        ATM.check_balance()
    elif choice==2:
        withdrawal_amount=int(input("enter amount to withdraw"))
        ATM.withdraw()
    print("thank you for using the ATM")
    if input("do you want to continue? (yes/no)")=="no":
        break

              
