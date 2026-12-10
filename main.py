#!/usr/bin/env python3

from solutions.day_five import day_five
from solutions.day_four import day_four
from solutions.day_one import day_one
from solutions.day_three import day_three
from solutions.day_two import day_two
from solutions.day_six import day_six


def print_result(part_one: int, part_two: int, num: int) -> None:
    """Prints pretty results for AoC"""

    print("--------------------------------------------")
    print(f"Day {num}")
    print(f"\tPart One: {part_one}")
    print(f"\tPart Two: {part_two}")
    print("")


def main() -> None:
    """Runs all AoC solutions"""

    # print_result(*day_one(), 1)
    # print_result(*day_two(), 2)
    # print_result(*day_three(), 3)
    # print_result(*day_four(), 4)
    # print_result(*day_five(), 5)
    print_result(*day_six(), 6)


if __name__ == "__main__":
    main()
