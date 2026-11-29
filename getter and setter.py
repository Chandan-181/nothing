class bankaccount:
    def __init__(self,balance):
        self.__balance=balance
    def get_balance(self):
        return self.__balance
    def set_balance(self,updated_balance):
        if updated_balance<0:
            print("error:balance cannot be negative")
        self.__balance=updated_balance
