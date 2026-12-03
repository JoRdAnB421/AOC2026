from itertools import combinations
from math import cos, sin, pi


def rotate(x, angle=pi):
    return (cos(pi/2)//1*x.real -sin(pi/2)//1*x.imag) + (sin(pi/2)//1*x.real + cos(pi/2)//1*x.imag)*1j

def compute_sq_dist(coord1, coord2):
    diff=coord2-coord1
    return diff.real**2 + diff.imag**2

def check_sq(coords, mymap):
    """Check if two diagonal coordinates define a square"""
    coord_diffs = (coords[1] - coords[0])/2
    coord_diffs_rotate = rotate(coord_diffs)
    
    mid_point = (coords[0]+coords[1])/2

    ## Check if other trees exist
    new_coords = (mid_point+coord_diffs_rotate, mid_point-coord_diffs_rotate)
    if compute_sq_dist(new_coords[0], coords[0])==compute_sq_dist(new_coords[1], coords[0]):
        if (new_coords[0] in mymap.keys())&(new_coords[1] in mymap.keys()):
            return coords+new_coords
    
    return False


def part_1(data):
    mymap = dict()
    for y, row in enumerate(data):
        row = row.rstrip()
        for x, ch in enumerate(row):
            if ch=="#":
                mymap[x+1j*y] = ch
    
    coord_pairs = combinations(mymap.keys(), 2)
    
    sq_coords=set()
    for pair in coord_pairs:
        diff=pair[0]-pair[1]
        if abs(diff.real)==abs(diff.imag):
            is_square = check_sq(pair, mymap)
            if is_square:
                sq_coords.add(is_square)
    
    
    return int(len(sq_coords)/2)

def part_2(data):
    mymap = dict()
    for y, row in enumerate(data):
        row = row.rstrip()
        for x, ch in enumerate(row):
            if ch=="#":
                mymap[x+1j*y] = ch
    
    coord_pairs = combinations(mymap.keys(), 2)
    
    sq_coords=set()
    for pair in coord_pairs:
        is_square = check_sq(pair, mymap)
        if is_square:
            sq_coords.add(is_square)
    return int(len(sq_coords)/2)