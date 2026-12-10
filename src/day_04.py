"""Advent of Code 2026 - Day 4

https://adventofcode.com/2026/day/4
"""


def parse(raw: str):
    return raw.strip().splitlines()


def part1(data) -> int | str:
    count = 0
    for line in data:
        size = 1
        while True:
            pointer = 0
            instructions = ["."] * size 
            while pointer < len(line):
                if line[pointer] != "?":
                    if instructions[pointer % len(instructions)] == ".": 
                        instructions[pointer % len(instructions)] = line[pointer]
                    elif instructions[pointer % len(instructions)] != line[pointer]: 
                        break
                
                pointer +=1
            
            if pointer < len(line): size += 1 
            else: 
                print(instructions)
                count += size
                break
            
    return count 



def part2(data) -> int | str:
    return part1(["".join(data)])
