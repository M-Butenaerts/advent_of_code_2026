"""Advent of Code 2026 - Day 3

https://adventofcode.com/2026/day/3
"""


def parse(raw: str):
    return [[c for c in l] for l in raw.strip().splitlines()]


def part1(data) -> int | str:
    count = 0
    for y in range(len(data)-1):
        for x in range(len(data[0])-1): 
            if data[y][x] == "#":
                print(f"first: {(y, x)}")
                for d in range(len(data[0])-x-1):
                    if data[y][x+d+1] == "#":
                        print(f"second: {(y, x+d+1)}")
                        print(f"val at point {(y+d+1, x)}: {data[y+d+1][x] if y+d+1 < len(data) else "" }")
                        print(f"val at point {(y+d+1, x+d+1)}: {data[y+d+1][x+d+1] if y+d+1 < len(data) else ""}")

                        if y+d+1 < len(data) and data[y+d+1][x] == "#" and data[y+d+1][x+d+1] == "#": count += 1
                        print(f"count: {count }")

    return count     


def part2(data) -> int | str:
    count = 0
    for y in range(len(data)):
        for x in range(len(data[0])): 
            if data[y][x] == "#":
                # print(f"first: {(y, x)}")
                                
                for y_ in range(len(data)):
                    for x_ in range(len(data[0])): 
                        if (y, x) != (y_, x_) and (y < y_ or x < x_) and data[y_][x_] == "#":
                            # print(f"second: {(y_, x_)}")
                                                        
                            d1 = y - y_ 
                            d2 = x - x_

                            
                            # print(f"diff: {(d1, d2)}")
                            # print(f"so third: {(y + d2, x-d1)}")
                            # print(f"so fourth: {(y_ + d2, x_-d1)}")
                            
                            if y + d2 < len(data) \
                                and y + d2 >= y \
                                and x - d1 < len(data[0]) \
                                and x - d1 >= 0 \
                                and y_ + d2 < len(data) \
                                and y_ + d2 >= y \
                                and x_ - d1 < len(data[0]) \
                                and x_ - d1 >= 0:
                                
                                # print("check")
                                if (data[y+d2][x-d1] == "#" and data[y_+d2][x_-d1] == "#"): 
                                    # print("verified")
                                    count += 1 
                            # print()
                                
    return count 