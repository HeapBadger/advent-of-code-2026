#!/usr/bin/env python3

from utils.read_input import read_input


def brute_force_pattern_detection(line: str) -> int:
    """Searches for and matches patterns in brute force style"""

    if not line:
        return 0

    for instruction_count in range(len(line)):
        instructions = {}
        valid = True

        for idx, color in enumerate(line):
            if color == "?":
                continue

            instruction_position = idx % (instruction_count + 1)

            if instruction_position in instructions:
                if instructions[instruction_position] != color:
                    valid = False
                    break

            else:
                instructions[instruction_position] = color

        if valid:
            return instruction_count + 1

    return len(line)


def day_four_a(barcodes: list[str]) -> int:
    """Calculate the minimum number of printer instructions required for each barcode"""

    num_of_instructions = 0

    for barcode in barcodes:
        num_of_instructions += brute_force_pattern_detection(barcode)

    return num_of_instructions


def day_four_b(split_up_barcode: list[str]) -> int:
    """Calculate the minimum number of printer instructions required for barcode"""

    single_barcode = "".join(split_up_barcode)
    return brute_force_pattern_detection(single_barcode)


def day_four() -> tuple[int, int]:
    """Solution to AoC 2026 Day 4"""

    file = read_input("data/day_four.txt")
    return day_four_a(file), day_four_b(file)


if __name__ == "__main__":
    part_one, part_two = day_four()

    print(f"Part One: {part_one}")
    print(f"Part Two: {part_two}")
