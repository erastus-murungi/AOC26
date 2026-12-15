from collections import Counter
from functools import reduce
from operator import mul, itemgetter
from heapq import nsmallest


def get_input(path) -> list[str]:
    with open(path, "r") as f:
        return f.read().splitlines()


def part1(inp: list[str]):
    return reduce(
        mul, map(lambda tup: int(itemgetter(0)(tup)), Counter(inp).most_common(3)), 1
    )


def part2(inp: list[str]):
    return reduce(
        mul,
        map(lambda t: int(t[0]), nsmallest(3, Counter(inp).items(), key=itemgetter(1))),
        1,
    )


if __name__ == "__main__":
    input_raw = get_input("input.txt")
    print(f"{part1(input_raw) = }, {part2(input_raw) = }")
