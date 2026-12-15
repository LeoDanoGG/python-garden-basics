#!/usr/bin/env python3
from dataclasses import dataclass


@dataclass
class Plant:
    name: str
    height: float
    age: int

    def show(self) -> None:
        print(f"{self.name}: {self.height:.1f}cm, {self.age} days old")

    def grow(self) -> None:
        self.height += 0.8

    def age_plant(self) -> None:
        self.age += 1


class Flower(Plant):
    def __init__(self, name, height, age, color):
        super().__init__(name, height, age)
        self.color = color
        self.bloomed = False

    def show_color(self) -> None:
        print(f"Color: {self.color}")

    def show(self) -> None:
        print(f"{self.name}: {self.height:.1f}cm, {self.age} days old")
        self.show_color()
        if (self.bloomed is False):
            print(f"{self.name} has not bloomed yet")
        else:
            print(f"{self.name} is blooming beautifully!")

    def bloom(self) -> None:
        self.bloomed = True

    def demo(self) -> None:
        print(f"[asking the {self.name} to bloom]")
        self.bloom()
        self.show()


class Tree(Plant):
    def __init__(self, name, height, age, diameter):
        super().__init__(name, height, age)
        self.diameter = diameter

    def show(self) -> None:
        print(f"{self.name}: {self.height:.1f}cm, {self.age} days old")
        print(f"Trunk diameter: {self.diameter:.1f}cm")

    def produce_shade(self) -> None:
        print(f"Tree {self.name} now produces a shade of ", end="")
        print(f"{self.height:.1f}cm long and {self.diameter:.1f}cm wide.")

    def demo(self) -> None:
        print(f"[asking the {self.name} to produce shade]")
        self.produce_shade()


class Vegetable(Plant):
    def __init__(self, name, height, age, harvest):
        super().__init__(name, height, age)
        self.harvest = harvest
        self.nuti_score = 0

    def grow(self) -> None:
        self.height += 2.1
        self.nuti_score += 1

    def show(self) -> None:
        print(f"{self.name}: {self.height:.1f}cm, {self.age} days old")
        print(f"Harvest season: {self.harvest}")
        print(f"Nutritional value: {self.nuti_score}")

    # Starts growing
    def demo(self) -> None:
        print(f"[make {self.name} grow and age for 20 days]")
        for i in range(1, 21):
            self.grow()
            self.age_plant()
        self.show()


def ft_plant_types() -> None:
    print("=== Garden Plant Types ===")
    plants = [
        Flower("Rose", 15, 10, "red"),
        Tree("Oak", 200, 365, 5),
        Vegetable("Tomato", 5, 10, "April"),
    ]
    for plant in plants:
        if plant is not plants[0]:
            print()
        print(f"=== {type(plant).__name__}")
        plant.show()
        plant.demo()


if (__name__ == "__main__"):
    ft_plant_types()
