from io import TextIOWrapper

from itertools import batched, zip_longest


def parse_input(file_handle:TextIOWrapper) -> list[str]:
    return [l.strip() for l in file_handle.readlines()]


def shortest_instruction_length(barcode:str) -> int:
    for length in range(1, len(barcode)):
        batches = batched(barcode, length)
        zips = zip_longest(*batches, fillvalue='?')
        sets = (set(z)-{'?'} for z in zips)
        if all(len(s)<2 for s in sets):
            return length
    return len(barcode)


def part1(problem_input:list[str]) -> int:
    return sum(shortest_instruction_length(barcode) for barcode in problem_input)


def part2(problem_input:list[str]) -> int:
    return shortest_instruction_length(''.join(problem_input))