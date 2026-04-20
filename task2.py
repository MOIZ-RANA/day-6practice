#  Add a new property to n object
class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
p1=Person("MOIZ",3)
p1.semester=2
print(p1.name)
print(p1.age)
print(p1.semester)