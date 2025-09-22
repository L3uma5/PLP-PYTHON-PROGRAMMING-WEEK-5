#Assignment 1: Design Your Own Class! 🏗️
#Create a class representing anything you like (a Smartphone, Book, or even a Superhero!).
#Add attributes and methods to bring the class to life!
#Use constructors to initialize each object with unique values.
#Add an inheritance layer to explore polymorphism or encapsulation.


class Superhero:
    def __init__(self, name, alias, power_level):
        self.name = name
        self.alias = alias
        self.power_level = power_level
    
    def introduce(self):
        print(f"I am {self.alias}, also known as {self.name}!")
    
    def use_power(self):
        print("Using generic superhero power... 💥")


# Subclasses (Inheritance + Polymorphism)
class Speedster(Superhero):
    def use_power(self):
        print(f"{self.alias} runs at the speed of light! ⚡")


class FlyingHero(Superhero):
    def use_power(self):
        print(f"{self.alias} soars through the skies! 🦅")


class StrongHero(Superhero):
    def use_power(self):
        print(f"{self.alias} lifts buildings with immense strength! 💪")


# Create objects
flash = Speedster("Barry Allen", "The Flash", 95)
superman = FlyingHero("Clark Kent", "Superman", 100)
hulk = StrongHero("Bruce Banner", "Hulk", 98)

# Demonstration
heroes = [flash, superman, hulk]

for hero in heroes:
    hero.introduce()
    hero.use_power()
    print("-" * 30)
