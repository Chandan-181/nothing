
class user:
    def __init__(self,username):
        self.username=username
    def login(self):
        print(f"{self.username} logged in")

class admin(user):
    def delete_user(self):
        print(f"{self.username} deleted a user")
a=admin("chandan")
b=user("chintu")
a.delete_user()
