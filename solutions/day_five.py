#!/usr/bin/env python3

import re
from collections import deque

from utils.read_input import read_input


def cmd_append(digits: list[int], num: int) -> list[int]:
    """Append a digits to the microwave display"""

    if digits[0] == 0:
        digits[0] = num

    else:
        digits.append(num)

    return digits


def cmd_multiply(digits: list[int], num: int) -> list[int]:
    """Multiply the microwave display by a given number"""

    return list(map(int, str(int("".join(map(str, digits))) * num)))


def cmd_divide(digits: list[int], num: int) -> list[int]:
    """Divide the microwave display by a given number"""

    return list(map(int, str(int("".join(map(str, digits))) // num)))


def cmd_swap(digits: list[int], nums: list[int]) -> list[int]:
    """Replace every occurence of digit with another on the microwave display"""

    return [nums[1] if val == nums[0] else val for val in digits]


def cmd_oct(digits: list[int]) -> list[int]:
    """Convert the microwave display to octal"""

    return list(map(int, oct(int("".join(map(str, digits))))[2:]))


def cmd_bksp(digits: list[int]) -> list[int]:
    """Remove the last digits from the microwave display"""

    if len(digits) > 1:
        digits.pop()

    else:
        digits[0] = 0

    return digits


def execute_cmd(digits: list[int], nums: list[int], cmd: str) -> list[int]:
    """Executes a microwave command (parses the appropriate symbol)"""

    if "*" in cmd:
        digits = cmd_multiply(digits, nums[0])
    elif "/" in cmd:
        digits = cmd_divide(digits, nums[0])
    elif "->" in cmd:
        digits = cmd_swap(digits, nums)
    elif "oct" in cmd:
        digits = cmd_oct(digits)
    elif "bksp" in cmd:
        digits = cmd_bksp(digits)
    else:
        digits = cmd_append(digits, nums[0])

    return digits


def execute_microwave_cmd(commands: list[str]) -> int:
    """Executes a sequence of commands and returns the microwave display number"""

    digits = [0]

    for cmd in commands:
        nums = [int(num) for num in re.findall(r"[0-9]+", cmd)]
        digits = execute_cmd(digits, nums, cmd)

    return int("".join(map(str, digits)))


def day_five_a(buttons: list[str]) -> int:
    """Find all reachable microwave numbers for three commands max"""

    reachable_digits = set()

    for first_command in buttons:
        reachable_digits.add(execute_microwave_cmd([first_command]))

        for second_command in buttons:
            reachable_digits.add(execute_microwave_cmd([first_command, second_command]))

            for third_command in buttons:
                reachable_digits.add(
                    execute_microwave_cmd(
                        [first_command, second_command, third_command]
                    )
                )

    return sum(reachable_digits)


def day_five_b(buttons: list[str]) -> int:
    """Find all reachable microwave numbers up to 4 digits"""

    reachable_digits = set()
    screen = deque([0])

    while screen:
        current_digit = screen.popleft()
        current_digits = list(map(int, str(current_digit)))

        for button in buttons:
            nums = [int(num) for num in re.findall(r"[0-9]+", button)]
            next_digits = execute_cmd(current_digits[:], nums, button)
            next_number = int("".join(map(str, next_digits)))

            if len(str(next_number)) <= 4 and next_number not in reachable_digits:
                reachable_digits.add(next_number)
                screen.append(next_number)

    return sum(reachable_digits)


def day_five() -> tuple[int, int]:
    """Solution to AoC 2026 Day 5"""

    file = read_input("data/day_five.txt")
    buttons = file[0].split(" ")
    return day_five_a(buttons), day_five_b(buttons)


if __name__ == "__main__":
    part_one, part_two = day_five()

    print(f"Part One: {part_one}")
    print(f"Part Two: {part_two}")
