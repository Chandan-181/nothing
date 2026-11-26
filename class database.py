class Database:
    def __init__(self):
        self.__storage={}#private
    def write(self,key,value):
        self.__storage[key]=value
    def read(self,key):
        if key in self.__storage:
            print(self.__storage[key])
        else:
            print("Key not found")

db=Database()
db.write("subs","100k")
db.write("name","chandan")
db.write("age","20")
db.read("subs")
db.read("name")
db.read("age")
