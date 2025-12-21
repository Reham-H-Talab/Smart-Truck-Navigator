from collections import deque
from problem import *

def bfs_search():
    queue = deque()
    queue.append((START, [START], 0))
    visited = set()
    visited.add(START)
    
    all_paths = []
    nodes_expanded = 0
    
    while queue and len(all_paths) < 5:
        current_pos, current_path, current_fuel = queue.popleft()
        nodes_expanded += 1
        
        if current_pos == GOAL:
            all_paths.append({
                'path': current_path.copy(),
                'fuel': current_fuel,
                'steps': len(current_path)
            })
            continue
        
        for neighbor in get_neighbors(current_pos):
            neighbor_pos = (neighbor[0], neighbor[1])
            move_cost = neighbor[2]
            new_fuel = current_fuel + move_cost
            
            if (neighbor_pos not in visited and 
                is_valid_position(neighbor_pos) and 
                new_fuel <= FUEL_CAPACITY):
                
                visited.add(neighbor_pos)
                new_path = current_path + [neighbor_pos]
                queue.append((neighbor_pos, new_path, new_fuel))
    
    if all_paths:
        best_path = min(all_paths, key=lambda x: x['fuel'])
        return best_path['path'], best_path['fuel'], nodes_expanded
    else:
        return None, 0, nodes_expanded
