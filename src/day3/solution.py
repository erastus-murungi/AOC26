from collections import defaultdict
from numbers import Integral

point = tuple[int, int]

unique_rotations = 0, 90, 180, 270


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


def value_within_bounds(value: int, value_max: int):
    return 0 <= value < value_max


def coordinates_with_bounds(p: point, p_max: point):
    (x, y), (x_max, y_max) = p, p_max
    return value_within_bounds(x, x_max) and value_within_bounds(y, y_max)


def can_add_square(p: point, dimension: int, grid: set[point], grid_size: point):
    x, y = p
    x_max, y_max = grid_size
    if not value_within_bounds(x + dimension, x_max) or not value_within_bounds(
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


def print_grid(grid: set[point], grid_size) -> str:
    x_max, y_max = grid_size
    return "\n".join(
        "".join("#" if (x, y) in grid else "." for y in range(y_max))
        for x in range(x_max)
    )

def variants_through_point(pr: int, pc: int, dim: int, grid: set[point]):
    result = []
    for dr in range(-dim, dim + 1):
        dc = dim - abs(dr)
        for dc in {dc, -dc}:
            corners = [
                (pr, pc),
                (pr + dr, pc + dc),
                (pr + dr + dc, pc + dc - dr),
                (pr + dc, pc - dr),
            ]
            if all(p in grid for p in corners):
                result.append(frozenset(corners))
    return result


def count_squares_with_rotation(s: str):
    grid, grid_size = parse_string_to_grid(s)
    x_max, y_max = grid_size
    assert (
        isinstance(x_max, Integral) and isinstance(x_max, Integral) and x_max == y_max
    )
    square_counts: defaultdict[int, set[frozenset[point]]] = defaultdict(set)

    for x, y in grid:
        for dim in range(1, max(y_max, x_max)):
            v_through = variants_through_point(x, y, dim, grid)
            for variant in v_through:
                if variant in square_counts[dim]:
                    continue
                square_counts[dim].add(variant)
    return sum(map(len, square_counts.values()))


def part2():
    return count_squares_with_rotation(get_input().strip())


if __name__ == "__main__":
    print(part2())
