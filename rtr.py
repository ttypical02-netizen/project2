class Human:
    def __init__(self,name="Human"):
        self.name= name
class Rocket:
    def __init__(self, brend):
        self.brend = brend
        self.astronauts = []

    def add_astronaut(self, Human):
        self.astronauts.append(Human)

    def print_astronauts_names(self):
        if self.astronauts!= []:
            print(f"Name of {self.brend} astronaut:")
            for astronaut in self.astronauts:
                print(astronaut.name)
            else:
                print(f"There are no astronaut in {self.brend}")

nick = Human("Nick")
kate = Human("Kate")
car = Rocket("Space Shuttle")

car.add_astronaut(nick)
car.add_astronaut(kate)
car.print_astronauts_names()