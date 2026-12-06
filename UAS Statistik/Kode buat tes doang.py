import heapq
import time
import random
import csv
import platform
import psutil
import gc
from collections import deque

# =====================================================================
# 1. GENERATOR PETA & VALIDASI O(1)
# =====================================================================
def generate_grid(rows, cols, obstacle_density):
    """Membuat peta acak. 0 = jalan, 1 = tembok."""
    grid = [[0 for _ in range(cols)] for _ in range(rows)]
    for r in range(rows):
        for c in range(cols):
            # Pastikan titik Start dan Goal bebas rintangan
            if (r, c) != (0, 0) and (r, c) != (rows - 1, cols - 1):
                if random.random() < obstacle_density:
                    grid[r][c] = 1
    return grid

def is_solvable(grid, start, goal):
    """Mengecek apakah peta punya jalan keluar menggunakan deque agar super cepat (O(1))."""
    rows, cols = len(grid), len(grid[0])
    queue = deque([start]) 
    visited = {start}
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    
    while queue:
        r, c = queue.popleft()
        if (r, c) == goal:
            return True
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 0 and (nr, nc) not in visited:
                visited.add((nr, nc))
                queue.append((nr, nc))
    return False

def generate_solvable_grid(rows, cols, obstacle_density):
    """Terus mengacak peta sampai ketemu yang ada jalan tembusnya."""
    while True:
        grid = generate_grid(rows, cols, obstacle_density)
        if is_solvable(grid, (0, 0), (rows - 1, cols - 1)):
            return grid

# =====================================================================
# 2. ALGORITMA DIJKSTRA
# =====================================================================
def dijkstra(grid, start, goal):
    """Algoritma pencarian tanpa arah (uninformed search)."""
    rows, cols = len(grid), len(grid[0])
    counter = 0 # Variabel pencegah error tie-breaker di antrean
    pq = [(0, counter, start)]
    visited = set()
    g_score = {start: 0}
    explored_nodes = 0
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    
    while pq:
        current_g, _, current_node = heapq.heappop(pq)
        
        if current_node in visited:
            continue
            
        visited.add(current_node)
        explored_nodes += 1
        
        # Berhenti jika tujuan tercapai
        if current_node == goal:
            return explored_nodes, current_g 
            
        for dx, dy in directions:
            nx, ny = current_node[0] + dx, current_node[1] + dy
            if 0 <= nx < rows and 0 <= ny < cols and grid[nx][ny] == 0:
                neighbor = (nx, ny)
                new_g = current_g + 1
                
                if neighbor not in g_score or new_g < g_score[neighbor]:
                    g_score[neighbor] = new_g
                    counter += 1
                    heapq.heappush(pq, (new_g, counter, neighbor))
                    
    return explored_nodes, float('inf')

# =====================================================================
# 3. ALGORITMA A* (A-STAR) - VERSI OPTIMAL TIE-BREAKER
# =====================================================================
def manhattan_distance(p1, p2):
    return abs(p1[0] - p2[0]) + abs(p1[1] - p2[1])

def a_star(grid, start, goal):
    """Algoritma pencarian terarah dengan heuristik Manhattan."""
    rows, cols = len(grid), len(grid[0])
    counter = 0
    
    # Hitung nilai heuristik (h) sejak dari titik Start
    initial_h = manhattan_distance(start, goal)
    
    # Trik optimal Tie-Breaker: Masukkan nilai negatif jarak (-0)
    pq = [(initial_h, -0, counter, start)] 
    
    visited = set()
    g_score = {start: 0}
    explored_nodes = 0
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    
    while pq:
        _, current_g_neg, _, current_node = heapq.heappop(pq)
        # Kembalikan jarak ke nilai positif aslinya
        current_g = -current_g_neg
        
        if current_node in visited:
            continue
            
        visited.add(current_node)
        explored_nodes += 1
        
        if current_node == goal:
            return explored_nodes, current_g
            
        for dx, dy in directions:
            nx, ny = current_node[0] + dx, current_node[1] + dy
            if 0 <= nx < rows and 0 <= ny < cols and grid[nx][ny] == 0:
                neighbor = (nx, ny)
                new_g = current_g + 1
                
                if neighbor not in g_score or new_g < g_score[neighbor]:
                    g_score[neighbor] = new_g
                    f_score = new_g + manhattan_distance(neighbor, goal)
                    counter += 1
                    # Trik Tie-Breaker Utama: Pakai -new_g agar jarak terjauh diprioritaskan
                    heapq.heappush(pq, (f_score, -new_g, counter, neighbor))
                    
    return explored_nodes, float('inf')

# =====================================================================
# 4. SISTEM BENCHMARKING & EKSPOR CSV (TANPA NOISE LINGKUNGAN UJI)
# =====================================================================
def run_benchmark():
    print("=== SPESIFIKASI LINGKUNGAN UJI ===")
    print(f"OS        : {platform.system()} {platform.release()}")
    print(f"Prosesor  : {platform.processor()}")
    print(f"Total RAM : {round(psutil.virtual_memory().total / (1024**3))} GB")
    print(f"Python    : {platform.python_version()}")
    print("==================================\n")
    
    grid_size = 100
    start = (0, 0)
    goal = (grid_size - 1, grid_size - 1)
    obstacle_density = 0.25 # Kepadatan tembok 25% sesuai template
    num_iterations = 30     # Syarat pengulangan sampel
    
    print(f"Memulai benchmarking pada {num_iterations} peta {grid_size}x{grid_size}...")
    
    results = []
    random.seed(42)
    
    for i in range(1, num_iterations + 1):
        grid = generate_solvable_grid(grid_size, grid_size, obstacle_density)
        
        # --- BLOK KONTROL NOISE ---
        gc.collect() # Bersihkan memori sisa dari iterasi sebelumnya
        gc.disable() # Matikan Garbage Collector agar timer tidak terdistraksi
        
        # 1. Eksekusi Dijkstra
        start_dijk = time.perf_counter()
        nodes_d, dist_d = dijkstra(grid, start, goal)
        time_dijkstra_ms = (time.perf_counter() - start_dijk) * 1000 
        
        # 2. Eksekusi A*
        start_astar = time.perf_counter()
        nodes_a, dist_a = a_star(grid, start, goal)
        time_astar_ms = (time.perf_counter() - start_astar) * 1000
        
        # Hidupkan kembali sistem memori normal
        gc.enable()
        # ---------------------------
        
        # VALIDASI: Pastikan kedua algoritma rutenya sama-sama optimal
        assert dist_d == dist_a, f"Error iterasi {i}: Jarak Dijkstra ({dist_d}) vs A* ({dist_a})"
        
        # Simpan hasil perulangan
        results.append([i, round(time_dijkstra_ms, 2), round(time_astar_ms, 2), nodes_d, nodes_a])
        print(f"Peta {i:02d} | Dijkstra: {time_dijkstra_ms:.2f} ms ({nodes_d} nodes) | A*: {time_astar_ms:.2f} ms ({nodes_a} nodes)")
        
    # Ekspor ke file CSV persis seperti kolom pada Topik08_Pathfinding_Data_Mahasiswa.xlsx
    csv_filename = 'dataset_pathfinding.csv'
    with open(csv_filename, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(['Peta', 'Dijkstra_ms', 'AStar_ms', 'Dijkstra_Nodes', 'AStar_Nodes'])
        writer.writerows(results)
        
    print(f"\n✅ Benchmarking selesai! File dataset mentah tersimpan di: {csv_filename}")

if __name__ == "__main__":
    run_benchmark()