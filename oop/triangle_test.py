class Rectangle:
    color = "red" # creating am attribute inside a class itself
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

obj1 = Rectangle(length=30, breadth=60)

print(obj1.length)

class Vehicle:
    running = False
    
    def __init__(self, owner):
        self.owner = owner
        
    def is_running(self):
        if self.running:
            print(f"{self.owner}'s vehicle car is running")
            
        else: 
            print(f"{self.owner}'s vehicle car is not running") 


v1 = Vehicle(owner="Tytan")
print(v1.owner)

class Car:
    def __init__(self, color, brand, max_speed, year):
        self.color = color
        self.brand = brand
        self.max_speed = max_speed
        self.year = year

my_car1 = Car(color="Blue", brand="Toyota", max_speed="100km/hr", year="1999")
print(my_car1.color)
print(my_car1.brand)
print(my_car1.max_speed)
print(my_car1.year)