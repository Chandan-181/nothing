class Database:
    def __init__(self):
        self.storage={}#private
    def write(self,key,value):
        self.storage[key]=value
    def read(self,key):
        if key in self.storage:
            print(self.storage[key])
        else:
            print("Key not found")

