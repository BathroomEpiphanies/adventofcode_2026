from io import TextIOWrapper

from more_itertools import sliding_window


def parse_input(file_handle:TextIOWrapper) -> str:
    return file_handle.readline()


distance:dict[tuple[str,str],int] = {(a,b):(j-i if j-i>0 else 6+(j-i)) for i,a in enumerate('roygbv') for j,b in enumerate('roygbv')}


def part1(problem_input:str) -> int:
    waypoints = 'r' + problem_input
    return sum(distance[(a,b)] for a,b in sliding_window(waypoints, 2))


def part2(problem_input:str) -> int:
    waypoints = 'r' + ''.join(sorted(problem_input, key=lambda x: 'rvbgyo'.index(x)))
    return sum(distance[(a,b)] for a,b in sliding_window(waypoints, 2))
