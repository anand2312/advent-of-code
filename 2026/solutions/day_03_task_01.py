import math
from collections import Counter, defaultdict
from itertools import combinations

from helpers import Puzzle


puzzle = Puzzle(day=3)

type Point = tuple[int, int]


def distance_squared(p1: Point, p2: Point) -> int:
    return sum([(px - qx) ** 2 for px, qx in zip(p1, p2)])


def is_square(p1: Point, p2: Point, p3: Point, p4: Point) -> bool:
    # the function assumes p1 != p2 != p3 != p4
    distances = [distance_squared(*pair) for pair in combinations([p1, p2, p3, p4], r=2)]
    counter = Counter(distances)
    d1, d2 = counter.most_common(2)
    # 4 sides, 2 diagonals; diagonal^2 = 2 x side^2 (but we're already keeping squared
    # values in the counter)
    # the square also has to be "grid aligned" - len(unique x coords) = 2
    xs = set([p[0] for p in [p1, p2, p3, p4]])
    return d1[1] == 4 and d2[1] == 2 and (2 * d1[0] == d2[0]) and len(xs) == 2


def form_square(p1: Point, p2: Point) -> tuple[Point, Point]:
    # given two points p1 and p2, return the other two points
    # that would form the four vertices of a grid-aligned square along with p1 and p2
    xs = set([p1[0], p2[0]])

    if len(xs) == 1:
        # p1 and p2 are on the same x
        side = abs(p1[1] - p2[1])
        p3, p4 = (p1[0] + side, p1[1]), (p2[0] + side, p2[1])
    else:
        # p1 and p2 are on the same y
        side = abs(p1[0] - p2[0])
        p3, p4 = (p1[0], p1[1] + side), (p2[0], p2[1] + side)

    return (p3, p4)


def main(lines: list[str]) -> int:
    trees: set[Point] = set()
    tree_per_row: dict[int, set[Point]] = defaultdict(set)
    for y, row in enumerate(lines):
        for x, pt in enumerate(row):
            if pt == "#":
                trees.add((x, y))
                tree_per_row[y].add((x, y))
    # return sum(1 if is_square(*pts) else 0 for pts in combinations(trees, 4))

    # for every two trees on the same row, check if the other two vertices
    # that'd form a square are also trees
    squares = 0
    for y, row in enumerate(lines):
        trees_this_row = tree_per_row[y]
        for (p1, p2) in combinations(trees_this_row, r=2):
            p3, p4 = form_square(p1, p2)
            if p3 in trees and p4 in trees:
                squares += 1
    return squares


if __name__ == "__main__":
    print(main(puzzle.sample_lines()))
    print(main(puzzle.lines()))