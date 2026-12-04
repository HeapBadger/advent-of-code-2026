#!/usr/bin/env python3

from utils.read_input import read_input


Coordinate = tuple[int, int]


def get_tree_locations(row: list[str]) -> list[int]:
    """Returns the column indices of all trees in a row."""

    return [idx for idx, val in enumerate(row) if val == "#"]


def day_three_a(forest: list[str]) -> int:
    """Counts all grid-aligned squares in the forest."""

    count = 0
    grid_size = len(forest)

    for row_idx, row in enumerate(forest):
        tree_locations = get_tree_locations(row)

        for tree_col in tree_locations:
            for other_trees_col in tree_locations:
                dist = other_trees_col - tree_col

                if dist <= 0:
                    continue

                target_row_idx = dist + row_idx

                if target_row_idx >= grid_size:
                    continue

                if (
                    forest[target_row_idx][tree_col] == "#"
                    and forest[target_row_idx][other_trees_col] == "#"
                ):
                    count += 1

    return count


def calculate_corners_diagonal(
    coord_one: Coordinate, coord_two: Coordinate
) -> tuple[Coordinate, Coordinate]:
    """
    Calculates the remaining corners using the midpoint and diagonal rotation method
    """

    coord_three = [0, 0]
    coord_three[0] = ((coord_one[0] + coord_two[0]) - (coord_two[1] - coord_one[1])) / 2
    coord_three[1] = ((coord_one[1] + coord_two[1]) + (coord_two[0] - coord_one[0])) / 2

    coord_four = [0, 0]
    coord_four[0] = ((coord_one[0] + coord_two[0]) + (coord_two[1] - coord_one[1])) / 2
    coord_four[1] = ((coord_one[1] + coord_two[1]) - (coord_two[0] - coord_one[0])) / 2
    return (coord_three, coord_four)


def calculate_corners_clockwise(
    coord_one: Coordinate, coord_two: Coordinate
) -> tuple[Coordinate, Coordinate]:
    """
    Calculates remaining corners by rotating the side vector 90 deg clockwise
    """

    coord_three = [0, 0]
    coord_three[0] = coord_two[0] - (coord_two[1] - coord_one[1])
    coord_three[1] = coord_two[1] + (coord_two[0] - coord_one[0])

    coord_four = [0, 0]
    coord_four[0] = coord_one[0] - (coord_two[1] - coord_one[1])
    coord_four[1] = coord_one[1] + (coord_two[0] - coord_one[0])
    return (coord_three, coord_four)


def calculate_corners_counterclockwise(
    coord_one: Coordinate, coord_two: Coordinate
) -> tuple[Coordinate, Coordinate]:
    """
    Calculates remaining corners by rotating the side vector 90 deg counter-clockwise
    """

    coord_three = [0, 0]
    coord_three[0] = coord_two[0] + (coord_two[1] - coord_one[1])
    coord_three[1] = coord_two[1] - (coord_two[0] - coord_one[0])

    coord_four = [0, 0]
    coord_four[0] = coord_one[0] + (coord_two[1] - coord_one[1])
    coord_four[1] = coord_one[1] - (coord_two[0] - coord_one[0])
    return (coord_three, coord_four)


def check_coordinate(coordinate: Coordinate, max_size: int) -> bool:
    """Checks if coordinate falls within the grid boundaries"""

    if any(loc < 0 or loc > (max_size - 1) for loc in coordinate):
        return False

    return True


def find_all_possible_coordiantes(
    coord_one: Coordinate, coord_two: Coordinate, max_size: int
) -> list[tuple[Coordinate, Coordinate]]:
    """Finds all possible pairs of remaining square corners"""

    possible_corners = []

    corner_one, corner_two = calculate_corners_diagonal(coord_one, coord_two)

    if check_coordinate(corner_one, max_size) and check_coordinate(
        corner_two, max_size
    ):
        possible_corners.append((corner_one, corner_two))

    corner_one, corner_two = calculate_corners_clockwise(coord_one, coord_two)

    if check_coordinate(corner_one, max_size) and check_coordinate(
        corner_two, max_size
    ):
        possible_corners.append((corner_one, corner_two))

    corner_one, corner_two = calculate_corners_counterclockwise(coord_one, coord_two)

    if check_coordinate(corner_one, max_size) and check_coordinate(
        corner_two, max_size
    ):
        possible_corners.append((corner_one, corner_two))

    return possible_corners


def day_three_b(forest: list[str]) -> int:
    """
    Counts all squares including titled squares in the forest.
    Uses Cartesian coordinates, midpoint calculations and vector rotation.
    """

    grid_size = len(forest)
    tree_coordinates = []

    for row_idx, row in enumerate(forest):
        tree_locations = get_tree_locations(row)

        for tree_col in tree_locations:
            tree_coordinates.append((row_idx, tree_col))

    tree_set = set(tree_coordinates)
    squares = set()  # only store unique values

    for idx, tree_coord in enumerate(tree_coordinates):
        for other_idx, other_tree_coord in enumerate(tree_coordinates):
            if idx >= other_idx:
                continue

            possible_corners = find_all_possible_coordiantes(
                tree_coord, other_tree_coord, grid_size
            )

            for corner_one, corner_two in possible_corners:
                if not all(float(x).is_integer() for x in corner_one + corner_two):
                    continue

                corner_one = tuple(int(x) for x in corner_one)
                corner_two = tuple(int(x) for x in corner_two)

                if corner_one not in tree_set or corner_two not in tree_set:
                    continue

                square = tuple(
                    sorted(
                        (
                            tuple(tree_coord),
                            tuple(other_tree_coord),
                            corner_one,
                            corner_two,
                        )
                    )
                )

                squares.add(square)  # add square coords if new

    return len(squares)


def day_three() -> Coordinate:
    """Solution to AoC 2026 Day 3"""

    file = read_input("data/day_three.txt")
    return day_three_a(file), day_three_b(file)


if __name__ == "__main__":
    part_one, part_two = day_three()

    print(f"Part One: {part_one}")
    print(f"Part Two: {part_two}")
