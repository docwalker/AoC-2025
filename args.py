import argparse


def get_input(input_file):
    with open(input_file, 'r') as f:
        input = f.readlines()
    return input

def aoc_args():
    parser = argparse.ArgumentParser(prog='Advent of Code argument parser',
                    description="Parses the input and part for an AoC problem so we don't reuse too much code",
                    epilog='Bottom Text')

    parser.add_argument("input", type=str, choices=['input', 'sample'])
    parser.add_argument("part", type=int, choices=[1,2])
    return parser.parse_args()
