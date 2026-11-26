class book:
    def __init__(self,title,author,year=-1):
        self.title=title
        self.author=author
        self.year=year
    def show_book(self):
        print(f"title:{self.title},author:{self.author},year:{self.year}")
book1=book("python","john",2022)
book2=book("java","smith",2021)
book3=book("c++","alice")  # This will use the default year value of -1
book1.show_book()
book2.show_book()
book3.show_book()