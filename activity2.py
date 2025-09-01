# Base class (optional)
class Vehicle:
    def move(self):
        raise NotImplementedError("Subclass must implement abstract method")


# Car class
class Car(Vehicle):
    def move(self):
        return "🚗 Driving on the road"


# Plane class
class Plane(Vehicle):
    def move(self):
        return "✈️ Flying in the sky"


# Boat class
class Boat(Vehicle):
    def move(self):
        return "🚤 Sailing on the water"


# Example usage of polymorphism
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    print(v.move())  # Each class defines move() differently
