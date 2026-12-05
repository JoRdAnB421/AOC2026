import re
from itertools import product

def min_number_instructions(line):
    """Computes the minimum number of instructions to produce the
    pattern, allowing the instructions to repeat
    """
    max_size=max(1, len(line))
    if line=="": return max_size

    all_char_set=set(line)
    if "?" in all_char_set:
        all_char_set.remove("?")
    
    for i in range(len(all_char_set),max_size):
        char_set = set(line[::i])

        if (len(char_set)==1)|((len(char_set)==2)&("?" in char_set)):
            maybe=True
            for j in range(1,i):
                char_set = set(line[j::i])
                if "?" in char_set:
                    char_set.remove("?")
                if (len(char_set)>1):
                    maybe=False 
                    break

            if maybe:
                max_size=i
                return max_size 

    return max_size
    

def part_1(data):
    num_instructions=0
    for i, line in enumerate(data):
        line=line.strip().strip("?")
        max_size = min_number_instructions(line)
        num_instructions+=max_size
    return num_instructions

def part_2(data):
    longline = "".join(data).replace("\n", "")
    return min_number_instructions(longline)