class calculator:
    def add(self,a,b,c=0):
        print(a+b+c)
class animal:
    def make_sound(self):
        print("none")
class Dog(animal):
    def __init__(self,name):
        self.name=name
    def make_sound(self):
        super().make_sound()
        print("bark")
d=Dog("doggy")
print(d.make_sound()) 