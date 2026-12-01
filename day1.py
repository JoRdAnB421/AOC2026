from collections import defaultdict
from functools import reduce

def part_1(data):
    d = defaultdict(int)
    for line in data:
        key = int(line.strip())
        d[key]+=1

    # Sort dictionary by values
    sorted_dict = dict(sorted(d.items(), key=lambda item: item[1], reverse=True))
    
    # Take top three
    val = reduce(lambda x,y: x*y , list(sorted_dict.keys())[:3])
    
    return val 

def part_2(data):
    d = defaultdict(int)
    for line in data:
        key = int(line.strip())
        d[key]+=1

    # Sort dictionary by values
    sorted_dict = dict(sorted(d.items(), key=lambda item: item[1]))
    
    # Take top three
    val = reduce(lambda x,y: x*y , list(sorted_dict.keys())[:3])
    
    return val 
