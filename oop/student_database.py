class Student:


    def __init__(self, first_name, last_name, other_name, Age, Department):
        self.first_name = first_name
        self.last_name = last_name
        self.other_name = other_name
        self.Age = Age
        self.Department = Department

    def full_name(self):
        print(f"Fullname: {self.first_name} {self.last_name} {self.other_name}") 


First_student = Student(first_name="Tytan", last_name="Grys", other_name="Lord", Age=19, Department="Politics")
print(First_student.Department)
print("..............")
First_student.full_name()
