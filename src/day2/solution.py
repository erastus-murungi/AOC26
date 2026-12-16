from heapq import heapify_max, heappop_max
from itertools import pairwise, repeat
from operator import itemgetter

SEQUENCE = "roygbv"
N_WAYPOINTS = 6


def get_input() -> str:
    with open("input.txt") as f:
        return f.read().strip()


def distance_to_next_waypoint(tup: tuple[str, str]) -> int:
    src, dst = tup
    dst_index = SEQUENCE.index(dst) + 1
    src_index = SEQUENCE.index(src) + 1
    if src_index < dst_index:
        return dst_index - src_index
    else:
        return (N_WAYPOINTS - src_index) + dst_index


def heapify_max_distance_as_key(inp: list[str], src: str):
    ps = list(map(lambda dst: (distance_to_next_waypoint((src, dst)), dst), inp))
    heapify_max(ps)
    return ps


def part_1() -> int:
    inp = pairwise("r" + get_input())
    return sum(map(distance_to_next_waypoint, inp))


def part_2() -> int:
    waypoints = list(get_input())
    total_distance, source = 0, "r"
    waypoints_heap = heapify_max_distance_as_key(waypoints, source)
    for _ in repeat(None, len(waypoints)):
        distance, destination = heappop_max(waypoints_heap)
        total_distance += distance
        if source == destination:
            continue
        # recompute distance from new source to every destination
        waypoints_heap = heapify_max_distance_as_key(
            list(map(itemgetter(1), waypoints_heap)), destination
        )
        source = destination
    return total_distance


if __name__ == "__main__":
    print(part_1())
    print(part_2())
