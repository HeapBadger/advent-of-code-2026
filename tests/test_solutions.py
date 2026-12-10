#!/usr/bin/env python3

from solutions.day_five import day_five
from solutions.day_four import day_four
from solutions.day_one import day_one
from solutions.day_three import day_three
from solutions.day_two import day_two
from solutions.day_six import day_six


def test_day_one():
    assert day_one() == (145344468, 11290448)


def test_day_two():
    assert day_two() == (3714, 6097)


def test_day_three():
    assert day_three() == (277, 1103)


def test_day_four():
    assert day_four() == (7928, 1844)


def test_day_five():
    assert day_five() == (17816, 39998223)

def test_day_five():
    assert day_five() == (17816, 39998223)

def test_day_six():
    assert day_six() == (1079, 0)
