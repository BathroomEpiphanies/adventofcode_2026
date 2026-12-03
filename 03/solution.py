from io import TextIOWrapper

from itertools import product


def parse_input(file_handle:TextIOWrapper) -> set[complex]:
    return {
        x+y*1j
        for y,row in enumerate(l.strip() for l in file_handle.readlines())
        for x,c in enumerate(row)
        if c=='#'
    }


def part1(problem_input:set[complex]) -> int:
    square_count:int = 0
    for p1,p2 in product(problem_input, problem_input):
        if p1==p2 or p1.imag != p2.imag:
            continue
        d = (p2-p1)*1j
        p3 = p1+d
        p4 = p2+d
        if p3 in problem_input and p4 in problem_input:
            square_count += 1
    return square_count//2


def part2(problem_input:set[complex]) -> int:
    square_count:int = 0
    for p1,p2 in product(problem_input, problem_input):
        if p1==p2:
            continue
        d = (p2-p1)*1j
        p3 = p1+d
        p4 = p2+d
        if p3 in problem_input and p4 in problem_input:
            square_count += 1
    return square_count//4


# def part1(problem_input:set[complex]) -> int:
#     square_count:int = 0
#     for corners in ((p1,p2,p1+(p2-p1)*1j,p2+(p2-p1)*1j)
#                     for p1,p2 in product(problem_input, problem_input)
#                     if p1!=p2 and p1.imag==p2.imag):
#         if all(c in problem_input for c in corners):
#             square_count += 1
#     return square_count//2
# 
# 
# def part2(problem_input:set[complex]) -> int:
#     square_count:int = 0
#     for corners in ((p1,p2,p1+(p2-p1)*1j,p2+(p2-p1)*1j)
#                     for p1,p2 in product(problem_input, problem_input)
#                     if p1!=p2):
#         if all(c in problem_input for c in corners):
#             square_count += 1
#     return square_count//4
