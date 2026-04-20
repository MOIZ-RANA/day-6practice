# create student class that takes name & marks of 3 students as arguments in constructor  then create a method to print the average
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def total(self):
        total_marks = sum(self.marks)
        avg = total_marks / len(self.marks)
        print(f"The average marks of {self.name} is {avg}")


s1 = Student("Ali", [22, 33, 22])
s1.total()

s1.name="moiz"
s1.total()
