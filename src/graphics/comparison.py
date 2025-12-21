import matplotlib.pyplot as plt
import numpy as np

def draw_performance_chart(results):
    algorithms = [r[0] for r in results]
    fuel_values = [r[2] for r in results]
    steps_values = [r[3] for r in results]
    nodes_values = [r[4] for r in results]
    
    x = np.arange(len(algorithms))
    width = 0.25
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    
    bars1 = ax1.bar(x - width/2, fuel_values, width, color='#FF6B6B', label='Fuel (L)', edgecolor='black')
    bars2 = ax1.bar(x + width/2, steps_values, width, color='#4ECDC4', label='Steps', edgecolor='black')
    
    ax1.set_xlabel('Algorithms')
    ax1.set_ylabel('Value')
    ax1.set_title('Fuel and Steps Comparison')
    ax1.set_xticks(x)
    ax1.set_xticklabels(algorithms)
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    
    for bar in bars1:
        height = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width()/2., height + 0.5,
                f'{height:.1f}', ha='center', va='bottom', fontsize=10)
    
    for bar in bars2:
        height = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width()/2., height + 0.5,
                f'{height}', ha='center', va='bottom', fontsize=10)
    
    bars3 = ax2.bar(x, nodes_values, width, color='#45B7D1', label='Nodes Expanded', edgecolor='black')
    
    ax2.set_xlabel('Algorithms')
    ax2.set_ylabel('Nodes')
    ax2.set_title('Exploration Efficiency')
    ax2.set_xticks(x)
    ax2.set_xticklabels(algorithms)
    ax2.legend()
    ax2.grid(True, alpha=0.3)
    
    for bar in bars3:
        height = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width()/2., height + 0.5,
                f'{height}', ha='center', va='bottom', fontsize=10)
    
    plt.suptitle('Search Algorithms Performance - 6×6 Grid', fontsize=16, fontweight='bold', y=1.05)
    plt.tight_layout()
    
    filename = "algorithms_performance_6x6.png"
    plt.savefig(filename, dpi=100, bbox_inches='tight')
    plt.close()
