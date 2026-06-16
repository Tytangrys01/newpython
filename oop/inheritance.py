class Animal:
    def __init__(self, name, kindom, stomach):
        self.name = name
        self.kindom = kindom
        self.stomach = stomach


#inheritance

class Dog(Animal):
    pass

my_dog = Dog(name="Tig", kindom="Chicken", stomach="4")
print(my_dog.kindom)