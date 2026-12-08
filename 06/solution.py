from io import TextIOWrapper

import numpy as np
from collections import defaultdict


def parse_input(file_handle:TextIOWrapper) -> dict[int,list[int]]:
    grid:defaultdict[int,list[int]] = defaultdict(list)
    for line in (l.strip() for l in file_handle.readlines()):
        n1_,ns_ = line.split('-')
        n1 = int(n1_)
        ns = ns_.split(',')
        for n2_ in ns:
            n2 = int(n2_)
            grid[n1].append(int(n2))
            grid[n2].append(int(n1))
    return grid


def arrange_diagonals(adj_matrix:dict[int,list[int]]) -> list[list[int]]:
    # Find corners (nodes with exactly two neighbors)
    # Start at one corner (first diagonal), find the next diagonal
    corners = [n for n in adj_matrix if len(adj_matrix[n])==2]
    diagonals:list[list[int]] = []
    # Found nodes in the latest iteration
    diagonal:list[int] = [corners[0]] 
    # All found nodes
    found:set[int] = set(diagonal) 
    while diagonal:
        diagonals.append(diagonal)
        # Look at neighbors to first element in last diagonal, not yet found. They will be two
        # Sort them on how many neighbors they have to start the diagonal.
        new_nodes = list(set(adj_matrix[diagonal[0]])-found)
        new_nodes = [n[1] for n in sorted( (len(adj_matrix[n]),n) for n in new_nodes)]
        found.update(new_nodes)
        diagonal = new_nodes
        # Look at neighbors to the rest of elements in last diagonal, add the ones (only one) not yet found
        for current in diagonals[-1][1:]:
            new_nodes = set(adj_matrix[current])-found
            found.update(new_nodes)
            diagonal.extend(new_nodes)
    return diagonals


def part1(problem_input:dict[int,list[int]]) -> int:
    diagonals = arrange_diagonals(problem_input)
    # Find middle diagonal, and middle element of that diagonal
    diagonal = diagonals[len(diagonals)//2]
    return diagonal[len(diagonal)//2]


def part2(problem_input:dict[int,list[int]]) -> str:
    diagonals = arrange_diagonals(problem_input)
    # Rearrange diagonals into rows and columns, use (x,y,1) homogenous vectors for affine transformation
    indices:dict[int,tuple[int,int,int]] = {}
    m = len(diagonals)//2
    for d,diagonal in enumerate(diagonals[:m+1]):
        indices |= {f:(d-c,c,1) for c,f in enumerate(diagonal)}
    for d,diagonal in enumerate(diagonals[m+1:]):
        indices |= {f:(m-c,d+c+1,1) for c,f in enumerate(diagonal)}
    
    # Coordinates in source space
    source = np.array([indices[1],indices[2],indices[3]], dtype=int).T
    # Coordinates in target space
    if len(indices)<10:
        target = np.array([[11,20,1],[10,22,1],[12,20,1]], dtype=int).T 
    else:
        target = np.array([[47,30,1],[29,59,1],[56,35,1]], dtype=int).T 
    # Transformation matrix from source to target space
    transformation = target @ np.linalg.inv(source)
    
    # Coordinate, in source space, of the requested light index
    if len(indices)<10:
        coord = indices[7]
    else:
        coord = indices[2026]
    # Coordinate in target space
    coord_ = transformation @ np.array(coord, dtype=int)
    
    ans = ','.join(str(round(v)) for v in coord_[0:2])
    return ans
