#Activity 2: Polymorphism Challenge! 🎭

#Create a program that includes animals or vehicles with the same action (like move()). However, make each class define move() differently (for example, Car.move() prints "Driving" 🚗, while Plane.move() prints "Flying" ✈️).


class Car:
    def move(self):
        return "Driving 🚗"


class Plane:
    def move(self):
        return "Flying ✈️"


class Boat:
    def move(self):
        return "Sailing 🚤"


class Bicycle:
    def move(self):
        return "Pedaling 🚴"


for vehicle in [Car(), Plane(), Boat(), Bicycle()]:
    print(vehicle.move())
