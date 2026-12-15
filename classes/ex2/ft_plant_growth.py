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


def ft_plant_growth(p: Plant):
    print("=== Garden Plant Growth ===")
    p.show()
    started = 0
    p.grow()
    p.age_plant()
    for i in range(1, 8):
        print(f"=== Day {i} ===")
        if (i == 1):
            started = p.height
        p.show()
        p.grow()
        p.age_plant()
    print(f"Growth this week: {round(p.height - started, 1)}cm")


if (__name__ == "__main__"):
    rose = Plant(name="Rose", height=25, age=30)
    ft_plant_growth(rose)
