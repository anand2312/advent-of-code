from collections import Counter
from operator import itemgetter

from helpers import Puzzle


puzzle = Puzzle(day=1)


def main(ids: list[int]) -> int:
    counts = Counter(ids)
    res = 1
    for (idx, (id, _)) in enumerate(sorted(counts.items(), key=itemgetter(1))):
        if idx < 3:
            res *= id
        else:
            break
    return res


if __name__ == "__main__":
    print(main([int(i) for i in puzzle.sample_lines()]))
    print(main(puzzle.intlines()))
