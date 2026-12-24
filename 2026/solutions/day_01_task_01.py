from collections import Counter

from helpers import Puzzle


puzzle = Puzzle(day=1)


def main(ids: list[int]) -> int:
    # return the product of the three most commonly occuring IDs
    counts = Counter(ids)
    res = 1
    for (idx, (id, _)) in enumerate(sorted(counts.items(), key=lambda x: x[1], reverse=True)):
        if idx < 3:
            res *= id
        else:
            break
    return res


if __name__ == "__main__":
    print(main([int (i) for i in puzzle.sample_lines()]))
    print(main(puzzle.intlines()))
    