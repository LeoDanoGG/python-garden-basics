#!/usr/bin/env python3
from dataclasses import dataclass


@dataclass
class Plant:
    name: str
    height: float
    age: int

    def show(self) -> None:
        print(f"{self.name}: {self.height:.1f}cm, {self.age} days old")

    def info(self) -> str:
        return f"{self.name}: {self.height:.1f}cm, {self.age} days old"

    def grow(self) -> None:
        self.height += 0.8

    def age_plant(self) -> None:
        self.age += 1


def set_height(plant: Plant, height: float) -> None:
    if (height > 0):
        plant.height = height
        print(f"Height updated: {height}cm")
    else:
        print(f"{plant.name}: Error, height can't be negative")
        print("Height update rejected")


def set_age(plant: Plant, age: int) -> None:
    if (age > 0):
        plant.age = age
        print(f"Age updated: {age} days")
    else:
        print(f"{plant.name}: Error, age can't be negative")
        print("Age update rejected")


def ft_garden_security() -> None:
    print("=== Garden Security System ===")
    plant = Plant("Rose", 15, 10)
    print(f"Plant created: {plant.info()}\n")
    for height, age in [(25, 30), (-25, -30)]:
        set_height(plant, height)
        set_age(plant, age)
        print()
    print(f"Current state: {plant.info()}")


if (__name__ == "__main__"):
    ft_garden_security()
