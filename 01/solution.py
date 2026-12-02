from io import TextIOWrapper

from collections import Counter
from functools import reduce
from operator import mul


def parse_input(file_handle:TextIOWrapper) -> list[int]:
    return [int(l) for l in file_handle.readlines()]


def part1(problem_input:list[int]) -> int:
    counter = Counter(problem_input)
    product = reduce(mul, (n for n,_ in counter.most_common(3)))
    return product


def part2(problem_input:list[int]) -> int:
    counter = Counter(problem_input)
    product = reduce(mul, (n for n,_ in counter.most_common()[-3:]))
    return product
