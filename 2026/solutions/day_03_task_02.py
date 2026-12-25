from itertools import combinations

from day_03_task_01 import Point
from helpers import Puzzle


puzzle = Puzzle(day=3)


def form_square(p1: Point, p2: Point) -> tuple[Point, Point]:
    # return the other two points that'll form a square;
    # not necessarily grid-aligned
    dx, dy = p1[0] - p2[0], p1[1] - p2[1]
    return (p1[0] - dy, p1[1] + dx), (p2[0] - dy, p2[1] + dx)

def main(lines: list[str]) -> int:
    trees: set[Point] = set()

    for y, row in enumerate(lines):
        for x, pt in enumerate(row):
            if pt == "#":
                trees.add((x, y))

    found = set()
    for (p1, p2) in combinations(sorted(trees), r=2):
        # picked p1, p2 without considering if they're on the same line
        # (in part 1 we specifically pick them from the same line to
        # keep it grid-aligned)
        p3, p4 = form_square(p1, p2)
        if p3 in trees and p4 in trees and len(set((p1, p2, p3, p4))) == 4:
            found.add(tuple(sorted((p1, p2, p3, p4))))
    return len(found)


if __name__ == "__main__":
    print(main(puzzle.sample_lines()))
    print(main(puzzle.lines()))