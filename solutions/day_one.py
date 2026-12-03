#!/usr/bin/env python3

from utils.read_input import read_input


def day_one() -> tuple[int, int]:
    """Solution to AoC 2026 Day 1"""

    file = read_input("data/day_one.txt")
    boxes = {}

    for value in file:
        boxes[value] = boxes.get(value, 0) + 1

    sorted_boxes = [key for key, value in sorted(boxes.items(),
                                                 key=lambda item: item[1])]
    highest = sorted_boxes[-3:]
    lowest = sorted_boxes[:3]

    product_highest = 1
    product_lowest = 1

    for box in highest:
        product_highest *= int(box)

    for box in lowest:
        product_lowest *= int(box)

    return product_highest, product_lowest


if __name__ == "__main__":
    part_one, part_two = day_one()

    print(f"Part One: {part_one}")
    print(f"Part Two: {part_two}")
