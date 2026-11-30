class student:
    def __init__(self,roll_no,name):
        self.name=name
        self.roll_no=roll_no
        self.__marks={}

    def get_marks(self):
        return self.__marks

    def add_marks(self,subject,marks):
        self.__marks[subject]=marks

    def calculate_average(self):
        total=0
        for marks in self.__marks.values():
            total+=marks
        average=total/len(self.__marks)
        return average

    def is_passed(self):
        has_failed=any(mark<35 for mark in self.__marks.values())
        if has_failed:
            print(f"{self.name} has failed")
        else:
            print(f"{self.name} has passed")


    def calculate_grade(self):
        print("grade:",end="")
        percentage=total/len(self.__marks)
        if percentage>=90:
            print("A")
        elif percentage>=85:
            print("B")
        else:
            print("C")
        
class report_card:
    @staticmethod
    def generate(student:student):
        student_marks=student.get_marks()
        print(f"name:{student.name}  rollno. {student.roll_no}")
        print("marks")
        for subject,marks in student_marks.items():
            print(f"{subject}-{marks}")
        print("--------------")
        print(f"average:{student.calculate_average()}")
        student.is_passed()
        student.calculate_grade()

a=student(1,"akash")        
a.add_marks("math",90)
a.add_marks("science",90)
report_card.generate(a)





