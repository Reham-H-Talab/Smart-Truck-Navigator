from problem import *

def dfs_search():
    stack = [(START, [START], 0, set([START]))]
    all_paths = []
    nodes_expanded = 0
    
    while stack and len(all_paths) < 3:
        current_pos, current_path, current_fuel, visited = stack.pop()
        nodes_expanded += 1
        
        if current_pos == GOAL:
            all_paths.append({
                'path': current_path.copy(),
                'fuel': current_fuel,
                'steps': len(current_path)
            })
            continue
        
        if len(current_path) >= 15 or current_fuel > FUEL_CAPACITY:
            continue
        
        for neighbor in get_neighbors(current_pos):
            neighbor_pos = (neighbor[0], neighbor[1])
            move_cost = neighbor[2]
            new_fuel = current_fuel + move_cost
            
            if (neighbor_pos not in visited and 
                is_valid_position(neighbor_pos) and 
                new_fuel <= FUEL_CAPACITY):
                
                new_visited = visited.copy()
                new_visited.add(neighbor_pos)
                new_path = current_path + [neighbor_pos]
                stack.append((neighbor_pos, new_path, new_fuel, new_visited))
    
    if all_paths:
        best_path = min(all_paths, key=lambda x: x['fuel'])
        return best_path['path'], best_path['fuel'], nodes_expanded
    else:
        return None, 0, nodes_expanded
