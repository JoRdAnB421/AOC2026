from itertools import product
import re

def map_to_function(instr, val):
    if instr.isdigit():
        return val*10 + int(instr)
    elif "*" in instr:
        return val*int(instr[1:])
    elif "/" in instr:
        return val//int(instr[1:])
    elif "->" in instr:
        change_vals = instr.split("->")
        return int(str(val).replace(change_vals[0], change_vals[1]))
    elif instr=="oct":
        return int(oct(val)[2:])
    elif instr=="bksp":
        return val//10
    
    
def part_1(data):
    base_instr = data[0].strip()
    # Without these required instructions the answer is always 0
    required_instr = re.findall(r"\[(0->\d+|\d+)\]", base_instr)
    
    # Combinations need to have at least 1 required instruction
    base_instr = base_instr.replace("[", "").replace("]", "")
    two_instr = [i for i in product(base_instr.split(" "), repeat=2) if len(set(i).intersection(set(required_instr)))>0]
    three_instr = [i for i in product(base_instr.split(" "), repeat=3) if len(set(i).intersection(set(required_instr)))>0]

    # Collect all instructions
    all_instr = required_instr + two_instr + three_instr
    all_vals = {}
    for instr in all_instr:
        val=0
        if type(instr)==tuple:
            for i in instr:
                val=map_to_function(i, val)
        else:
            val=map_to_function(instr, val)
        all_vals[val] = instr

    return sum(all_vals.keys())

def part_2(data):
    base_instr = data[0].strip()
    # Without these required instructions the answer is always 0
    required_instr = re.findall(r"\[(0->\d+|\d+)\]", base_instr)

    # Combinations need to have at least 1 required instruction
    base_instr = base_instr.replace("[", "").replace("]", "").split(" ")

    # starting values
    start_vals = [map_to_function(instr, 0) for instr in required_instr]
    unique_vals = set(start_vals)

    still_possible=True
    current_vals = start_vals
    while still_possible==True:
        new_vals = [map_to_function(instr, val) for instr in base_instr for val in current_vals if map_to_function(instr, val)//10000==0]
        new_vals = set(new_vals)
        current_vals = list(new_vals.difference(unique_vals))
        unique_vals.update(new_vals)

        if len(current_vals)==0:
            still_possible=False
    return sum(unique_vals)