#!/usr/bin/env python3

from enum import Enum
from typing import Self


class Tower(Enum):
    LEFT = 0
    MIDDLE = 1
    RIGHT = 2


class ToH:
    def __init__(self, n: int) -> Self:
        self.left = list(range(n, 0, -1))
        self.middle = []
        self.right = []

    def _towerToField(self, t: Tower) -> list[int]:
        match t:
            case Tower.LEFT:
                return self.left
            case Tower.MIDDLE:
                return self.middle
            case Tower.RIGHT:
                return self.right

    def move(self, src: Tower, dst: Tower):
        x = self._towerToField(src)
        y = self._towerToField(dst)
        a = x.pop()
        if not y or y[-1] > a:
            y.append(a)
        else:
            x.append(a)
            raise ValueError("Hanoi rule violated.")

    def solve(self):
        assert len(self.middle) == 0, "not a starting position"
        assert len(self.right) == 0, "not a starting position"

        def solve_rec(n: int, src: list[int], aux: list[int], dst: list[int]):
            if not n:
                return
            solve_rec(n - 1, src, dst, aux)
            dst.append(src.pop())
            solve_rec(n - 1, aux, src, dst)

        solve_rec(len(self.left), self.left, self.middle, self.right)

    def __str__(self) -> str:
        return f"Left: {self.left}, Middle: {self.middle}, Right: {self.right}"


def renameMR(t: Tower):
    match t:
        case Tower.LEFT:
            return t
        case Tower.MIDDLE:
            return Tower.RIGHT
        case Tower.RIGHT:
            return Tower.MIDDLE


def renameML(t: Tower):
    match t:
        case Tower.LEFT:
            return Tower.MIDDLE
        case Tower.MIDDLE:
            return Tower.LEFT
        case Tower.RIGHT:
            return t


def solution_sequence(n: int) -> list[tuple[Tower, Tower]]:
    if not n:
        return []
    tmp = solution_sequence(n - 1)
    return (
        [tuple(map(renameMR, x)) for x in tmp]
        + [(Tower.LEFT, Tower.RIGHT)]
        + [tuple(map(renameML, x)) for x in tmp]
    )


if __name__ == "__main__":
    n = int(input("Tower height: "))
    t = ToH(n)
    print("Before", t)
    t.solve()
    print("After", t)
