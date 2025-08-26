# Assignment 2 - Polymorphism Challenge
class Vehicle:
    def move(self):
        pass  # This will be overridden

class Car(Vehicle):
    def move(self):
        print("Driving")

class Bike(Vehicle):
    def move(self):
        print("Riding")

class Plane(Vehicle):
    def move(self):
        print("Flying")

# Test polymorphism
vehicles = [Car(), Bike(), Plane()]