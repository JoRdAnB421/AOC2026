def part_1(data):
    line = data[0].strip()
    
    letter_map = {
        "r":1,
        "o":2,
        "y":3,
        "g":4,
        "b":5,
        "v":6
    }

    current_pos="r"
    dist=0
    for pos in line:
        dist_to_next = (letter_map[pos]-letter_map[current_pos])
        if dist_to_next<=0:
            dist+=len(letter_map) + dist_to_next
        else:
            dist+=dist_to_next
        current_pos=pos
    return dist

def part_2(data):
    line = data[0].strip()
    
    letter_ord = {
        "r":10,
        "o":2,
        "y":3,
        "g":4,
        "b":5,
        "v":6
    }

    line_sorted = "".join(sorted(line, key=lambda x: letter_ord[x], reverse=True))
    return part_1([line_sorted])