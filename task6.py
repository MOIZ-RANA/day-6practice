#  Inheritace in polymorphism 
class Vehicle:
    def __init__(self,brand,model):
        self.brand=brand
        self.model=model
class Car(Vehicle):
    def move(self):
        print("move")
class Boat(Vehicle):
    def move(self):
        print("Sail")
class Plane(Vehicle):
    def move(self):
        print("Fly")
c1=Car("ford", "Mustang")
b1=Boat("Alpsi", "2004")
p1=Plane("Boeng","717")
for x in (c1,b1,p1):
    print(x.brand)
    print(x.model)
    x.move()