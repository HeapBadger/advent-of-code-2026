#!/usr/bin/env python3

from utils.read_input import read_input


def day_two_a(path: list[str]) -> int:
    """Robot follows way points until programmed path complete"""

    map_pattern = ["r", "o", "y", "g", "b", "v"]

    map_index = -1
    path_index = 0
    part_one = -1

    while path_index < len(path):  # traverse map until all waypoints found
        map_index = (map_index + 1) % len(map_pattern)

        if map_pattern[map_index] == path[path_index]:
            path_index += 1  # waypoint reached, look for next waypoint

        part_one += 1  # count robot steps

    return part_one


def find_farthest_waypoint(path, pattern, map_index):
    """Find the farthest available waypoint"""

    longest_distance = 0
    next_waypoint = None
    next_index = None

    for idx, waypoint in enumerate(pattern):

        if waypoint not in path:
            continue

        distance = (idx - map_index - 1) % len(pattern) + 1

        if distance > longest_distance:
            longest_distance = distance
            next_waypoint = waypoint
            next_index = idx

    return next_waypoint, next_index, longest_distance


def day_two_b(path: list[str]) -> int:
    """
    Calculates longest path distance robot can take with letters in
    programmed path aka from available moves
    """

    map_pattern = ["r", "o", "y", "g", "b", "v"]

    part_two = 0
    map_index = 0
    remaining_moves = path.copy()

    while remaining_moves:

        waypoint, map_index, distance = find_farthest_waypoint(
            remaining_moves,
            map_pattern,
            map_index
        )

        part_two += distance
        remaining_moves.remove(waypoint)

    return part_two



def day_two() -> tuple[int, int]:
    """Solution to AoC 2026 Day 2"""

    file = read_input("data/day_two.txt")
    path = list(file[0])  # robot's programmed path

    return day_two_a(path), day_two_b(path)


if __name__ == "__main__":
    part_one, part_two = day_two()

    print(f"Part One: {part_one}")
    print(f"Part Two: {part_two}")

