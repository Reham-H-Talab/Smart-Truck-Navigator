import time
import matplotlib.pyplot as plt
from algorithms.bfs import bfs_search
from algorithms.dfs import dfs_search
from algorithms.astar import a_star_search
from graphics.plotter import draw_path
from graphics.comparison import draw_performance_chart
from problem import *

def show_map():
    symbols = {
        'T': '🚚',
        'G': '⛽',
        'R': '⬜',
        'M': '🏔️',
        'O': '⬛'
    }
    
    print("\n" + "=" * 40)
    print("6×6 CITY MAP")
    print("=" * 40)
    
    for i in range(GRID_SIZE):
        for j in range(GRID_SIZE):
            print(symbols[CITY_MAP[i][j]], end=' ')
        print()
    
    print("=" * 40)
    print("Truck 🚚 → Garage ⛽")
    print("Road ⬜(1L) | Mountain 🏔️(3L)")
    print(f"Fuel Capacity: {FUEL_CAPACITY}L")
    print("=" * 40)

def show_image(image_path, title):
    try:
        img = plt.imread(image_path)
        plt.figure(figsize=(8, 8))
        plt.imshow(img)
        plt.title(title, fontsize=14, fontweight='bold', pad=20)
        plt.axis('off')
        plt.tight_layout()
        plt.show()
    except FileNotFoundError:
        print(f"   ✗ Could not find image: {image_path}")

def main():
    print("\n" + "=" * 60)
    print("AI SEARCH ALGORITHMS - 6×6 GRID")
    print("=" * 60)
    
    show_map()
    
    results = []
    image_files = []
    
    print("\n[1] Running BFS Algorithm...")
    start_time = time.time()
    path_bfs, fuel_bfs, nodes_bfs = bfs_search()
    bfs_time = time.time() - start_time
    
    if path_bfs:
        results.append(('BFS', path_bfs, fuel_bfs, len(path_bfs), nodes_bfs, bfs_time))
        print(f"   ✓ Found path: {len(path_bfs)} steps, {fuel_bfs:.1f}L fuel")
        draw_path(path_bfs, "BFS", fuel_bfs)
        image_files.append('bfs_path_6x6.png')
    else:
        print("   ✗ No path found")
    
    print("\n[2] Running DFS Algorithm...")
    start_time = time.time()
    path_dfs, fuel_dfs, nodes_dfs = dfs_search()
    dfs_time = time.time() - start_time
    
    if path_dfs:
        results.append(('DFS', path_dfs, fuel_dfs, len(path_dfs), nodes_dfs, dfs_time))
        print(f"   ✓ Found path: {len(path_dfs)} steps, {fuel_dfs:.1f}L fuel")
        draw_path(path_dfs, "DFS", fuel_dfs)
        image_files.append('dfs_path_6x6.png')
    else:
        print("   ✗ No path found")
    
    print("\n[3] Running A* Algorithm...")
    start_time = time.time()
    path_astar, fuel_astar, nodes_astar = a_star_search()
    astar_time = time.time() - start_time
    
    if path_astar:
        results.append(('A*', path_astar, fuel_astar, len(path_astar), nodes_astar, astar_time))
        print(f"   ✓ Found path: {len(path_astar)} steps, {fuel_astar:.1f}L fuel")
        draw_path(path_astar, "A*", fuel_astar)
        image_files.append('astar_path_6x6.png')
    else:
        print("   ✗ No path found")
    
    if results:
        print("\n" + "=" * 60)
        print("FINAL RESULTS")
        print("=" * 60)
        
        print(f"\n{'Algorithm':<10} {'Fuel':<10} {'Steps':<10} {'Nodes':<10} {'Time':<10}")
        print("-" * 50)
        
        for algo_name, path, fuel, steps, nodes, algo_time in results:
            print(f"{algo_name:<10} {fuel:<10.1f} {steps:<10} {nodes:<10} {algo_time:<10.3f}")
        
        print("\n" + "=" * 60)
        print("GENERATING VISUALIZATIONS...")
        print("=" * 60)
        
        draw_performance_chart(results)
        image_files.append('algorithms_performance_6x6.png')
        
        print("\n" + "=" * 60)
        print("DISPLAYING GENERATED IMAGES")
        print("=" * 60)
        
        for img_file in image_files:
            if img_file == 'bfs_path_6x6.png':
                show_image(img_file, 'BFS Algorithm Path')
            elif img_file == 'dfs_path_6x6.png':
                show_image(img_file, 'DFS Algorithm Path')
            elif img_file == 'astar_path_6x6.png':
                show_image(img_file, 'A* Algorithm Path')
            elif img_file == 'algorithms_performance_6x6.png':
                show_image(img_file, 'Algorithms Performance Comparison')
        
        print("\n" + "=" * 60)
        print("GENERATED FILES")
        print("=" * 60)
        
        print("\n📁 Image Files Saved:")
        for img_file in image_files:
            print(f"   ✓ {img_file}")
            
        print("\n📋 Path Details:")
        for algo_name, path, fuel, steps, nodes, algo_time in results:
            print(f"\n{algo_name}:")
            print(f"  Path: {path}")
            print(f"  Steps: {steps}")
            print(f"  Fuel: {fuel:.1f}L")
            print(f"  Nodes expanded: {nodes}")
            print(f"  Time: {algo_time:.3f}s")
    else:
        print("\n❌ No algorithms found a valid path")
    
    print("\n" + "=" * 60)
    print("✅ PROJECT COMPLETED!")
    print("=" * 60)

if __name__ == "__main__":
    main()
