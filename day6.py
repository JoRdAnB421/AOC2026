from collections import defaultdict, deque
import json, math

def part_1(data):
    all_connections = defaultdict(set)
    for line in data:
        start, ends = line.strip().split("-")
        if "," in ends:
            all_ends = set(ends.split(","))
            for i in all_ends:
                all_connections[i].update([start])
        else:
            all_ends = set([ends])
            all_connections[ends].update([start])
        all_connections[start].update(all_ends)
    
   
    current_grid = all_connections
    found_centre=False
    while not found_centre:
        edges = dict(((key, vals) for key, vals in current_grid.items() if len(vals)==3))
        inner = dict(((key, vals) for key, vals in current_grid.items() if len(vals)==4))

        current_grid = dict([(key, vals.difference(edges)) for key, vals in inner.items()])
  
        if len(current_grid)==1:
            found_centre=True
    return tuple(current_grid.keys())[0]

def part_2(data):
    all_connections = defaultdict(set)
    for line in data:
        start, ends = line.strip().split("-")
        if "," in ends:
            all_ends = set(ends.split(","))
            for i in all_ends:
                all_connections[i].update([start])
        else:
            all_ends = set([ends])
            all_connections[ends].update([start])
        all_connections[start].update(all_ends)

    current_grid = all_connections
    found_centre=False
    coord_map = {}

    # Compute the first layer
    corners = dict(((key, vals) for key, vals in current_grid.items() if len(vals)==2))
    current_pos = list(corners.keys())[0]
    coord_map = {current_pos: 0+0j}
    used = set([current_pos])

    layer=0
    direction=1
    while not found_centre:
        ### Find the edges, corners and inner sections, define labels as sets for comparison
        corners = dict(((key, vals) for key, vals in current_grid.items() if len(vals)==2))
        edges   = dict(((key, vals) for key, vals in current_grid.items() if len(vals)==3))
        inner   = dict(((key, vals) for key, vals in current_grid.items() if len(vals)==4))

        edges_set = set(edges.keys())
        corners_set = set(corners.keys())

        for i in range(len(edges)+len(corners)):
            # Check options and limit to those in the edge set that haven't already been used
            current_options = current_grid[current_pos].copy()
            next_pos=current_options.intersection(edges_set).difference(used)

            if len(next_pos)==0:
                # At the end of edge so check if there is an available corner
                next_pos=current_options.intersection(corners_set).difference(used)
                if len(next_pos)==0:
                    # Triggers when reached the end of one loop
                    break

                if len(next_pos)==1:
                    # If there is an available connected corner, jump to at and rotate the direction
                    next_pos=next_pos.pop()
                
                    coord_map[next_pos] = coord_map[current_pos] + direction
                    direction*=1j

            elif len(next_pos)==1:           
                # Edge space to step to
                next_pos=next_pos.pop()
                coord_map[next_pos] = coord_map[current_pos] + direction
            
            elif len(next_pos)==2:
                # We are on the first corner of a loop, need to choose correct connection
                if layer!=0:
                    # If not the first corner then need to make sure stepping to the right one space is a connection
                    # that also connects to the node one space right and one space down
                    check_node = [key for key, val in coord_map.items() if val == (layer+1+(layer-1)*1j)]
                    valid_connectors = all_connections[check_node[0]]
                    next_pos=next_pos.intersection(valid_connectors).pop()
                else:
                    # If this is the start, free to pick any connection to set the orientation
                    next_pos=min(next_pos)

                coord_map[next_pos] = coord_map[current_pos] + direction
            
            current_pos=next_pos
            used.add(next_pos)
        
        current_grid = dict([(key, vals.difference(edges)) for key, vals in inner.items()])
        if len(current_grid)>1:
            corners = dict(((key, vals) for key, vals in current_grid.items() if len(vals)==2))
            next_pos = current_options.intersection(set(corners.keys())).pop()
        else:
            found_centre=True
            next_pos = set(current_grid.keys()).pop()

        used.add(next_pos)
        layer+=1
        direction=1
        coord_map[next_pos] = coord_map[current_pos] + direction
        current_pos=next_pos

        
    ## extract needed vals
    x = coord_map["1"]
    y = coord_map["2"]
    z = coord_map["3"]
    
    # This is what we want to find the position of
    p = coord_map["2026"]


    # Defining the step axis vectors from x pos
    base_xy_step = y-x
    base_xz_step = z-x
    base_xp_step = p-x

    ## Weights (a,b) defined from
    # P = X + a*base_xy_step + b*base_xz_step
    top = (base_xz_step.imag*base_xp_step.real - base_xz_step.real*base_xp_step.imag)
    bottom = (base_xz_step.imag*base_xy_step.real - base_xz_step.real*base_xy_step.imag)
    a_weight = top/bottom
    if base_xz_step.real!=0:
        b_weight = (base_xp_step.real - a_weight*base_xy_step.real)/base_xz_step.real
    else:
        b_weight = (base_xp_step.imag - a_weight*base_xy_step.imag)/base_xz_step.imag

    actual_x = 47+30j
    actual_y = 29+59j
    actual_z = 56+35j
    
    actual_xy_step = actual_y-actual_x
    actual_xz_step = actual_z-actual_x
    
    actual_p = actual_x + a_weight*actual_xy_step + b_weight*actual_xz_step
    return actual_p
