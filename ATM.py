users={"chandan":{"password":"chan","balance":10000000000},
       "user1":{"password":"pass1","balance":10000},
       "user2":{"password":"pass2","balance":20000}}
class ATM:
    def __init__(self,users):
        self.users=users
        self.current_user=None
    def user_login(self):
            username=input("enter your username:")
            password=input("enter your password:")
            if username in self.users and self.users[username]["password"]==password:
                print("login successfull")
                self.current_user=username        
                return True
            else:
                print("invalid username or password")
                return False
    def check_balance(self):
        print(self.users[self.current_user]["balance"])
    def withdraw(self,amount):
        if amount<=0:
            print("invalid amount")
        elif amount<=self.users[self.current_user]["balance"]:
            self.users[self.current_user]["balance"]-=amount
            print("withdrawal successfull")
            self.check_balance()
        else:
            print("insufficient balance")
            
    def deposit(self,amount):
        if amount>0:
            self.users[self.current_user]["balance"]+=amount
            print("deposit successfull")
            self.check_balance()
        else:
            print("invalid amount")
    def menu_driven(self):
        print("1.check balance\n2.deposit amount\n3.withdraw amount\n4.exit")
atm=ATM(users)
atm.user_login()
while True:
    atm.menu_driven()
    choice=int(input("enter your choice:"))
    if choice==1:
        print("balance:")
        atm.check_balance()
        
    elif choice==2:
        amount=int(input("enter amount to deposit:"))
        atm.deposit(amount)
    elif choice==3:
        amount=int(input("enter amount to withdraw:"))
        atm.withdraw(amount)
    elif choice==4:
        print("quiting...")
        break
    else:
        print("invalid choice")