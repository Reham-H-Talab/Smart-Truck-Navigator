import matplotlib.pyplot as plt
import matplotlib.patches as patches
from problem import *

def draw_path(path, algorithm_name, fuel_used):
    colors = {
        'T': 'gold',
        'G': 'limegreen',
        'R': 'white',
        'M': 'sienna',
        'O': 'dimgray'
    }
    
    fig, ax = plt.subplots(figsize=(10, 10))
    
    for i in range(GRID_SIZE):
        for j in range(GRID_SIZE):
            road_type = CITY_MAP[i][j]
            color = colors[road_type]
            
            rect = patches.Rectangle((j, GRID_SIZE-1-i), 1, 1, 
                                    linewidth=2, 
                                    edgecolor='black',
                                    facecolor=color,
                                    alpha=0.9)
            ax.add_patch(rect)
            
            if (i, j) == START:
                ax.text(j + 0.5, GRID_SIZE-1-i + 0.5, '🚚',
                       fontsize=24, ha='center', va='center')
            elif (i, j) == GOAL:
                ax.text(j + 0.5, GRID_SIZE-1-i + 0.5, '⛽',
                       fontsize=24, ha='center', va='center')
    
    if path and len(path) > 1:
        path_x = []
        path_y = []
        
        for cell in path:
            x = cell[1] + 0.5
            y = GRID_SIZE - 1 - cell[0] + 0.5
            path_x.append(x)
            path_y.append(y)
        
        ax.plot(path_x, path_y, color='red', linewidth=4, zorder=5, alpha=0.9)
        ax.scatter(path_x, path_y, color='darkred', s=100, zorder=10, alpha=0.9)
        
        for k in range(len(path) - 1):
            start_cell = path[k]
            end_cell = path[k + 1]
            
            x1 = start_cell[1] + 0.5
            y1 = GRID_SIZE - 1 - start_cell[0] + 0.5
            x2 = end_cell[1] + 0.5
            y2 = GRID_SIZE - 1 - end_cell[0] + 0.5
            
            dx = x2 - x1
            dy = y2 - y1
            
            if abs(dx) > 0 or abs(dy) > 0:
                ax.arrow(x1, y1, dx*0.8, dy*0.8,
                        head_width=0.2, head_length=0.25,
                        fc='darkred', ec='darkred',
                        linewidth=3, alpha=0.9, zorder=6)
    
    ax.set_xlim(0, GRID_SIZE)
    ax.set_ylim(0, GRID_SIZE)
    ax.set_aspect('equal')
    ax.set_xticks([])
    ax.set_yticks([])
    
    title = f'{algorithm_name}\nSteps: {len(path)} | Fuel: {fuel_used:.1f}L'
    plt.title(title, fontsize=16, fontweight='bold', pad=20)
    
    plt.tight_layout()
    
    safe_name = algorithm_name.replace('*', 'star').lower()
    filename = f"{safe_name}_path_6x6.png"
    plt.savefig(filename, dpi=120, bbox_inches='tight')
    plt.close()
