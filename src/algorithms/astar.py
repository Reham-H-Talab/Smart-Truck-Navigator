import heapq
from problem import *

def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def a_star_search():
    open_list = []
    heapq.heappush(open_list, (0, START, [START], 0))
    
    g_score = {START: 0}
    f_score = {START: heuristic(START, GOAL)}
    nodes_expanded = 0
    
    while open_list:
        current_f, current_pos, current_path, current_fuel = heapq.heappop(open_list)
        nodes_expanded += 1
        
        if current_pos == GOAL:
            fuel_used = calculate_path_fuel(current_path)
            return current_path, fuel_used, nodes_expanded
        
        for neighbor in get_neighbors(current_pos):
            neighbor_pos = (neighbor[0], neighbor[1])
            move_cost = neighbor[2]
            new_fuel = current_fuel + move_cost
            
            if not is_valid_position(neighbor_pos) or new_fuel > FUEL_CAPACITY:
                continue
            
            tentative_g = g_score[current_pos] + move_cost
            
            if neighbor_pos not in g_score or tentative_g < g_score[neighbor_pos]:
                g_score[neighbor_pos] = tentative_g
                f = tentative_g + heuristic(neighbor_pos, GOAL)
                f_score[neighbor_pos] = f
                new_path = current_path + [neighbor_pos]
                heapq.heappush(open_list, (f, neighbor_pos, new_path, new_fuel))
    
    return None, 0, nodes_expanded
