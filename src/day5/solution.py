from collections import defaultdict
from pprint import pprint
import networkx as nx
import matplotlib.pyplot as plt
from math import isqrt

input_raw = """
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""


def get_input():
    with open("input.txt") as f:
        return f.read().strip()


def build_grid(inp: str):
    grid = defaultdict(set)
    for line in inp.splitlines():
        source, rest = line.split("-")
        for destination in rest.split(","):
            grid[source].add(destination)
            grid[destination].add(source)
    return grid


def find_corners(grid: defaultdict[str, set[str]]):
    return [vertex for vertex in grid.keys() if len(grid[vertex]) == 2]


def part_1():
    grid = build_grid(get_input())
    # print_graph(grid)
    return max(grid, key=lambda k: len(grid[k]))


def dimensions(grid: defaultdict[str, set[str]]):
    num_nodes = len(grid)
    return isqrt(num_nodes)


def traverse_from_corner(
    grid: defaultdict[str, set[str]],
    corner: str,
    n_layers: int,
    visit_count: defaultdict[str, int],
):
    current_layer = [corner]
    next_layer = []
    visited = set()
    while n_layers:
        while current_layer:
            src = current_layer.pop()
            if src in visited:
                continue
            visited.add(src)
            visit_count[src] += 1
            next_layer += grid[src]
        current_layer = next_layer
        next_layer = []
        n_layers -= 1
    for elem in next_layer:
        visit_count[elem] += 1


def traverse_from_corner_and_return_final_layer(
    grid: defaultdict[str, set[str]],
    corner: str,
    n_layers: int,
    visit_count: defaultdict[str, int],
):
    current_layer = [corner]
    next_layer = []
    visited = set()
    while n_layers:
        while current_layer:
            src = current_layer.pop()
            if src in visited:
                continue
            visited.add(src)
            visit_count[src] += 1
            next_layer += grid[src]
        current_layer = next_layer
        next_layer = []
        n_layers -= 1
    return current_layer


def work(grid: defaultdict[str, set[str]]):
    visit_count: defaultdict[str, int] = defaultdict(int)
    corners = find_corners(grid)
    dim = dimensions(grid)
    final_corner = corners.pop()
    for corner in corners:
        traverse_from_corner(grid, corner, dim - 1, visit_count)

    last_layer = traverse_from_corner_and_return_final_layer(
        grid, final_corner, dim - 1, visit_count
    )
    for elem in set(last_layer):
        visit_count[elem] += 1
    middle = min(last_layer, key=visit_count.get)

    print(f"{dim=} {sum(visit_count.values())=}")
    return middle


def print_graph(grid):
    G = nx.DiGraph()
    for source in grid:
        for dest in grid[source]:
            G.add_edge(source, dest)
    pos = nx.spring_layout(G, seed=42)
    nx.draw(
        G,
        pos=pos,
        with_labels=True,
        node_color="lightblue",
        node_size=1200,
        font_weight="bold",
        arrowsize=15,
    )
    plt.show()


if __name__ == "__main__":
    g = build_grid(input_raw.strip())
    # print(work(g))

    print(work(build_grid(get_input())))
    # print(find_corners(g))

    # g = build_grid(get_input())
    # print(find_corners(g))
    #
    # print(dimensions(g))

    # print_graph(g)
    # # pprint(g)
    # # print(max(g, key=g.get))
    # print(part_1())
