import timeit
from collections import defaultdict
from numbers import Integral

point = tuple[int, int]


def parse_string_to_grid(s: str) -> tuple[set[point], point]:
    grid = set()
    lines = s.splitlines()
    for x, line in enumerate(lines):
        for y, char in enumerate(line):
            if char == "#":
                grid.add((x, y))
    return grid, (len(lines), len(lines[0]))


def get_input() -> str:
    with open("input.txt") as f:
        return f.read().strip()


def has_square_been_counted(
    p: point, dimension: int, counter: defaultdict[int, set[point]]
) -> bool:
    x, y = p
    for i in range(1, dimension):
        top_left_corner = x - i, y - i
        if top_left_corner in counter[i]:
            return True
    return False


def within_bounds(value: int, value_max: int):
    return 0 <= value < value_max


def can_add_square(p: point, dimension: int, grid: set[point], grid_size: point):
    x, y = p
    x_max, y_max = grid_size
    if not within_bounds(x + dimension, x_max) or not within_bounds(
        y + dimension, y_max
    ):
        return False
    if not ((x + dimension), y) in grid:
        return False
    if not (x, (y + dimension)) in grid:
        return False
    return (x + dimension, y + dimension) in grid


def count_squares(s: str):
    grid, grid_size = parse_string_to_grid(s)
    x_max, y_max = grid_size
    assert (
        isinstance(x_max, Integral) and isinstance(x_max, Integral) and x_max == y_max
    )
    square_counts: defaultdict[int, set[point]] = defaultdict(set)

    for x, y in grid:
        for dim in range(1, (min(x_max - x, y_max - y))):
            p = (x, y)
            if has_square_been_counted(p, dim, square_counts):
                pass
            if can_add_square(p, dim, grid, grid_size):
                square_counts[dim].add(p)

    return sum(map(len, square_counts.values()))


def part1():
    return count_squares(get_input().strip())


if __name__ == "__main__":
    # g = parse_string_to_grid(input_raw.strip())
    # print(g)
    # # print(can_add_square((1, 1), 3, g, (5, 5)))
    # result = count_squares(input_raw.strip())
    # print(result)
    # result = count_squares(input_raw.strip())
    result = count_squares(get_input().strip())
    print(result)

    elapsed = timeit.timeit(part1, number=100)
    print(f"Average time: {elapsed / 10000:.6f}s")


    """361
Average time: 0.001217s

Process finished with exit code 0"""
