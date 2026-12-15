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


if (__name__ == "__main__"):
    rose = Plant(name="Rose", height=25, age=30)
    sun = Plant(name="Sunflower", height=80, age=45)
    cactus = Plant(name="Cactus", height=15, age=120)
    print("=== Garden Plant Registry ===")
    print(f"{rose.name}: {rose.height}cm, {rose.age} days old")
    print(f"{sun.name}: {sun.height}cm, {sun.age} days old")
    print(f"{cactus.name}: {cactus.height}cm, {cactus.age} days old")
