from typing import Literal
from helpers import Puzzle


puzzle = Puzzle(day=2)


# waypoints are a repeating string of roygbv...
type Waypoints = Literal["r",  "o", "y", "g", "b", "v"]

def next_waypoint_of(colour: Waypoints, i: int) -> int:
    """Returns the steps needed to be taken to reach the next waypoint of `colour`,
    from current posn i."""
    shift = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
    r = i % 6
    # within one roygbv, is the letter we're going to to the left
    # or right of our current pos?
    to_right = shift[colour] > r
    if to_right:
        return shift[colour] - r
    else:
        return 6 - (r - shift[colour])

def main(program: list[Waypoints]) -> int:
    idx = 0
    for colour in program:
        idx += next_waypoint_of(colour, idx)
    return idx


if __name__ == "__main__":
    print(main(puzzle.sample()))  # type: ignore
    print(main(puzzle.lines()[0]))  # type: ignore