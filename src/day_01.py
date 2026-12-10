"""Advent of Code 2026 - Day 1

https://adventofcode.com/2026/day/1
"""


def parse(raw: str):
    return raw.strip().splitlines()


def part1(data) -> int | str:
    counter = {}
    for d in data:
        if d in counter.keys(): counter[d] +=1
        else: counter[d] = 1

    sorted_counter = [(k, counter[k]) for k in counter.keys() ]
    sorted_counter.sort(key=lambda i: (-i[1]))
    return int(sorted_counter[0][0]) * int(sorted_counter[1][0]) * int(sorted_counter[2][0]) 

def part2(data) -> int | str:
    counter = {}
    for d in data:
        if d in counter.keys(): counter[d] +=1
        else: counter[d] = 1

    sorted_counter = [(k, counter[k]) for k in counter.keys() ]
    sorted_counter.sort(key=lambda i: (i[1]))
    return int(sorted_counter[0][0]) * int(sorted_counter[1][0]) * int(sorted_counter[2][0]) 
