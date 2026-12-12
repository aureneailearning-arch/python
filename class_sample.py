
from greet import greet_simple_hello

class sample_building:
    def __init__(self, name, floors):
        self.name = name
        self.floors = floors

    def display_info(self):
        print(f"Building Name: {self.name}")
        print(f"Number of Floors: {self.floors}")

    def add_floor(self,number_of_floors=1):
        self.floors += number_of_floors  # self.floors = self.floors + number_of_floors
        print(f"Added {number_of_floors} floors. Total floors now: {self.floors}")


building1 = sample_building("Aurene AI Tower", 50)
print(building1.name)
print(building1.floors)

print(type(building1))

building1.display_info()
building1.add_floor(5)
building1.display_info()




name=   "Aurene AI"
greet_simple_hello(name)