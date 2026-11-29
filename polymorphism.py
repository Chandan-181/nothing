class Student:
    def __init__(self,name,age):
        self.__name=name
        self.__age=age#private
    def get_name(self):#getter
        return self.__name
    def set_name(self,name):#setter
        self.__name=name
    def set_age(self,age):
        if isinstance(age,int):
            self.__age=age
        else:
            print("error")
s=Student("chandan",22)
print(s.get_name())

s.set_name("chintu")
print(s.get_name())
s.set_age("100")