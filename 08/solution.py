from io import TextIOWrapper

from math import floor, sqrt


def parse_input(file_handle:TextIOWrapper) -> tuple[str,int,int]:
    seed = file_handle.readline().strip().split(' ')[-1]
    start = int(file_handle.readline().strip().split(' ')[-1])
    length = int(file_handle.readline().strip().split(' ')[-1])
    return (seed,start,length)


def find_char(seed:str, position:int) -> str:
    # Find the character at some position in the seed.
     
    # If the sought position is in the original seed, return it.
    if position<=len(seed):
        return seed[position-1]
    
    # Find how many seed iterations that are needed to cover the sought
    # position.
    seed_iterations = floor(sqrt(1/4+2*(position-len(seed))))
    seed_length = len(seed) + seed_iterations*(seed_iterations+1)//2
    if seed_length<position:
        seed_iterations += 1
        seed_length += seed_iterations
    
    # If the sought position is in the i'th seed round, the i'th seed
    # round started at position i in the seed. Since it is reversed the
    # difference between the length after the i'th seed round and the
    # sought position needs to be added to the iteratively sought
    # position.
    positions_from_back = seed_length-position
    return find_char(seed, seed_iterations+positions_from_back)


def part1(problem_input:tuple[str,int,int]) -> str:
    seed,start,length = problem_input
    return ''.join(find_char(seed, i) for i in range(start,start+length))


def part2(problem_input:tuple[str,int,int]) -> str:
    seed,start,length = problem_input
    start = start + 100_000_000_000_000
    return ''.join(find_char(seed, i) for i in range(start,start+length))
