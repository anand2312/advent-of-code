from collections import Counter
from operator import itemgetter

from helpers import Puzzle
from day_02_task_01 import Waypoints, next_waypoint_of


puzzle = Puzzle(day=2)


# re-order the program so that we cover the most distance
# starting at idx = 0 (colour r), keep picking the next colour
# from `program` that maximises next_waypoint_of(colour, idx)

def main(program: str) -> int:
    idx, used = 0, 0
    counts = Counter(program)

    while used < len(program):
        distances = {k: next_waypoint_of(k, idx) for k in "roygbv"}
        best_colour = max(distances, key=lambda x: distances[x] if counts[x] > 0 else -1)
        counts[best_colour] -= 1
        idx += distances[best_colour]
        used += 1

    return idx


if __name__ == "__main__":
    print(main(puzzle.sample()))
    print(main(puzzle.lines()[0]))