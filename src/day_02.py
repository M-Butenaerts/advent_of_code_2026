"""Advent of Code 2026 - Day 2

https://adventofcode.com/2026/day/2
"""


def parse(raw: str):
    return [c for c in raw.strip()]


def part1(data) -> int | str:
    pattern = "roygbv"
    pointer = 0
    last_d = "r"
    for d in data: 
        if last_d == d:
            pointer += 1 
        while d != pattern[pointer % len(pattern)]:
            pointer += 1
        last_d = d
    return pointer 

def part2(data) -> int | str:
    pattern = [c for c in "oygbv"]
    pattern.reverse()
    return part1("r" * data.count("r") + "".join([c * data.count(c) for c in pattern]))
