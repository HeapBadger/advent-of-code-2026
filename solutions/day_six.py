#!/usr/bin/env python3

from collections import deque

from utils.read_input import read_input


def bfs_distances(graph: dict[int, set[int]], source: int) -> dict[int, int]:
    """
    Calculates the shortest distance from a source node to every
    reachable node using Breadth-First Search.
    """

    queue = deque([source])
    distances = {source: 0}

    while queue:
        current = queue.popleft()

        for neighbor in graph.get(current, set()):
            if neighbor not in distances:
                distances[neighbor] = distances[current] + 1
                queue.append(neighbor)

    return distances


def add_edge(graph: dict[int, set[int]], node: int, neighbors: set[int]) -> None:
    """Adds undirected edges between a node and its neighbors."""

    graph.setdefault(node, set()).update(neighbors)

    for neighbor in neighbors:
        graph.setdefault(neighbor, set()).add(node)


def process_line(line: str) -> tuple[int, set[int]]:
    """
    Parses a line by containing a node and its connected neighbors.
    """

    try:
        line = line.strip().split("-")
        node = int(line[0])
        neighbors = {int(num) for num in line[1].strip().split(",")}
    except ValueError as err:
        raise ValueError(f"Node is not a valid integer: {err}") from err

    return node, neighbors


def day_six_a(file: list[str]) -> int:
    """
    Finds center of graph.

    The graph center is identified as the node with the minimum eccentricity
    (the smallest maximum shortest-path distance to all other nodes).
    """

    graph: dict[int, set[int]] = {}

    for line in file:
        node, neighbors = process_line(line)
        add_edge(graph, node, neighbors)

    min_eccentricity = 0
    center = None

    for node in graph:
        max_path = max(bfs_distances(graph, node).values())

        if not center or min_eccentricity > max_path:
            center = node
            min_eccentricity = max_path

    return center


def four_node_cycle(graph: dict[int, set[int]]):
    cycles = set()

    for node in graph:
        for neighbor in graph[node]:
            for next_neighbor in graph[neighbor]:
                if next_neighbor == node:
                    continue

                for next_next_neighbor in graph[next_neighbor]:
                    if next_next_neighbor in (neighbor, node):
                        continue

                    if node in graph[next_next_neighbor]:
                        cycle = frozenset(
                            {node, neighbor, next_neighbor, next_next_neighbor}
                        )
                        cycles.add(cycle)

    for cycle in cycles:
        print(cycle)

    return cycles


def day_six_b(file: list[str]) -> int:
    """
    ???
    """

    graph: dict[int, set[int]] = {}

    coords = {
        1: (47, 30),
        2: (29, 59),
        3: (56, 35),
    }

    for line in file:
        node, neighbors = process_line(line)
        add_edge(graph, node, neighbors)

    vector_1_2 = (coords[2][0] - coords[1][0], coords[2][1] - coords[1][1])
    vector_1_3 = (coords[3][0] - coords[1][0], coords[3][1] - coords[1][1])

    print(f"vector_1_2: {vector_1_2}\tvector_1_3: {vector_1_3}")
    print(
        f"Distances 2: {bfs_distances(graph, 2)}\t \
        Distances 3: {bfs_distances(graph, 3)}"
    )
    print(graph)
    four_node_cycle(graph)

    return 0  # coords[2026]


def day_six() -> tuple[int, int]:
    """Solution to AoC 2026 Day 6"""

    file = read_input("data/day_six.txt")
    return day_six_a(file), day_six_b(file)


if __name__ == "__main__":
    part_one, part_two = day_six()

    print(f"Part One: {part_one}")
    print(f"Part Two: {part_two}")
