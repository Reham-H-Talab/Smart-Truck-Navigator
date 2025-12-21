GRID_SIZE = 6
FUEL_CAPACITY = 50
START = (0, 0)
GOAL = (5, 5)

CITY_MAP = [
    ['T', 'R', 'M', 'R', 'M', 'R'],
    ['R', 'O', 'R', 'M', 'R', 'M'],
    ['M', 'R', 'R', 'R', 'O', 'R'],
    ['R', 'M', 'R', 'O', 'M', 'R'],
    ['R', 'R', 'M', 'R', 'R', 'O'],
    ['M', 'R', 'M', 'R', 'M', 'G']
]

FUEL_COSTS = {
    'R': 1,
    'M': 3,
    'O': 1000,
    'T': 0,
    'G': 0
}

def get_neighbors(pos):
    row, col = pos
    neighbors = []
    
    directions = [
        (-1, 0), (1, 0), (0, -1), (0, 1),
        (-1, -1), (-1, 1), (1, -1), (1, 1)
    ]
    
    for dr, dc in directions:
        new_row = row + dr
        new_col = col + dc
        
        if 0 <= new_row < GRID_SIZE and 0 <= new_col < GRID_SIZE:
            road_type = CITY_MAP[new_row][new_col]
            cost = FUEL_COSTS[road_type]
            
            if abs(dr) == 1 and abs(dc) == 1:
                cost = cost * 1.5
            
            neighbors.append((new_row, new_col, cost))
    
    return neighbors

def calculate_path_fuel(path):
    if not path or len(path) < 2:
        return 0
    
    total_fuel = 0
    for i in range(1, len(path)):
        prev = path[i-1]
        curr = path[i]
        
        dx = abs(curr[1] - prev[1])
        dy = abs(curr[0] - prev[0])
        
        road_type = CITY_MAP[curr[0]][curr[1]]
        base_cost = FUEL_COSTS[road_type]
        
        if dx == 1 and dy == 1:
            total_fuel += base_cost * 1.5
        else:
            total_fuel += base_cost
    
    return total_fuel

def is_valid_position(pos):
    row, col = pos
    if 0 <= row < GRID_SIZE and 0 <= col < GRID_SIZE:
        return CITY_MAP[row][col] != 'O'
    return False
