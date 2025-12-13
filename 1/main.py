import os
import math
from ..args import aoc_args, get_input
from pathlib import Path

val = 50
zero_count = 0
def part1():
    # Part 1 - Count how many times it lands on 0

    for i in input:
        dir = i[0]
        vec = int(i[1:])

        if dir == "R":
            val += vec
        else:
            val -= vec

        val = val % 100

        if val == 0:
            zero_count +=1
    return zero_count
    
def part2():
    # Part 2 Count how many times it passes or lands on 0

    # really dumb solution
    for i in input:
        dir = i[0]
        vec = int(i[1:])
        for j in range(vec):
            if dir == "R":
                val +=1
            else:
                val -=1

            if val == 100:
                val = 0
            if val == -1:
                val = 99
            
            if val == 0:
                zero_count += 1
    return zero_count



if __name__ == "__main__":
    
    args = aoc_args()
    input = get_input(Path(__file__).parent / args.input)

    if args.part == 1:
        ret = part1(input)
    if args.part == 2:
        ret = part2(input)
    print(ret)
    