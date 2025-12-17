class Animal:
    def sound(self):
        print("Animal makes a sound")

class Dog(Animal):
    def sound(self):
        print("Dog barks")

class Cat(Animal):
    def sound(self):
        print("Cat meows")

# Function showing runtime polymorphism
def make_sound(animal):
    animal.sound()   # same function call, different output based on object

d = Dog()
c = Cat()
a = Animal()

make_sound(d)
make_sound(c)
make_sound(a)