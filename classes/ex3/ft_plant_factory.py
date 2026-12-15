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


def ft_plant_factory():
    print("=== Plant Factory Output ===")
    new_plant = Plant("Rose", 25, 30)
    print("Created: ", end="")
    new_plant.show()
    new_plant = Plant("Oak", 200, 365)
    print("Created: ", end="")
    new_plant.show()
    new_plant = Plant("Cactus", 5, 90)
    print("Created: ", end="")
    new_plant.show()
    new_plant = Plant("Sunflower", 80, 45)
    print("Created: ", end="")
    new_plant.show()
    new_plant = Plant("Fern", 15, 120)
    print("Created: ", end="")
    new_plant.show()


if (__name__ == "__main__"):
    ft_plant_factory()
