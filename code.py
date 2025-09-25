def bfs(grid, start, goal):
    rows, cols = len(grid), len(grid[0])
    queue = deque([(start, [start])])
    visited = set([start])

    while queue:
        (x, y), path = queue.popleft()
        if (x, y) == goal:
            return path, len(path), len(visited)

        for dx, dy in [(1,0), (-1,0), (0,1), (0,-1)]:
            nx, ny = x + dx, y + dy
            if 0 <= nx < rows and 0 <= ny < cols and grid[nx][ny] == 0 and (nx, ny) not in visited:
                visited.add((nx, ny))
                queue.append(((nx, ny), path + [(nx, ny)]))

    return None, float("inf"), len(visited)


# -------------------------------
# Uniform Cost Search (Dijkstra)
# -------------------------------
def uniform_cost_search(grid, start, goal):
    rows, cols = len(grid), len(grid[0])
    pq = [(0, start, [start])]
    visited = {}

    while pq:
        cost, (x, y), path = heapq.heappop(pq)
        if (x, y) == goal:
            return path, cost, len(visited)

        if (x, y) in visited and visited[(x, y)] <= cost:
            continue
        visited[(x, y)] = cost

        for dx, dy in [(1,0), (-1,0), (0,1), (0,-1)]:
            nx, ny = x + dx, y + dy
            if 0 <= nx < rows and 0 <= ny < cols and grid[nx][ny] >= 0:
                new_cost = cost + grid[nx][ny]
                heapq.heappush(pq, (new_cost, (nx, ny), path + [(nx, ny)]))

    return None, float("inf"), len(visited)



import heapq
from collections import deque
import numpy as np

def print_path_on_grid(grid, path):
    display = grid.copy().astype(str)
    for (x, y) in path:
        display[x][y] = "*"
    print("\nFinal Path on Grid:")
    for row in display:
        print(" ".join(row))

# -------------------------------
# A* Search
# -------------------------------
def heuristic(a, b):
    # Manhattan distance
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def astar(grid, start, goal):
    rows, cols = len(grid), len(grid[0])
    pq = [(heuristic(start, goal), 0, start, [start])]
    visited = {}

    while pq:
        f, g, (x, y), path = heapq.heappop(pq)
        if (x, y) == goal:
            return path, g, len(visited)

        if (x, y) in visited and visited[(x, y)] <= g:
            continue
        visited[(x, y)] = g

        for dx, dy in [(1,0), (-1,0), (0,1), (0,-1)]:
            nx, ny = x + dx, y + dy
            if 0 <= nx < rows and 0 <= ny < cols and grid[nx][ny] >= 0:
                new_g = g + grid[nx][ny]
                f = new_g + heuristic((nx, ny), goal)
                heapq.heappush(pq, (f, new_g, (nx, ny), path + [(nx, ny)]))

    return None, float("inf"), len(visited)


def load_map(filename):
    """
    Reads a text file map where:
    0 = free cell
    1 = obstacle
    >1 = terrain cost
    """
    grid = []
    with open(filename, "r") as f:
        for line in f:
            grid.append([int(x) for x in line.strip().split()])
    return np.array(grid)

# -------------------------------
# Main Runner
# -------------------------------
if __name__ == "__main__":
    # Example map file
    filename = "map1.txt"   # keep map1.txt in same folder
    grid = load_map(filename)

    start = (0, 0)
    goal = (4, 4)

    print("Running BFS...")
    path, cost, expanded = bfs(grid, start, goal)
    if path:
        print(f"Path: {path}\nPath Cost: {cost}\nNodes Expanded: {expanded}")
        print_path_on_grid(grid, path)

    print("\nRunning UCS...")
    path, cost, expanded = uniform_cost_search(grid, start, goal)
    if path:
        print(f"Path: {path}\nPath Cost: {cost}\nNodes Expanded: {expanded}")
        print_path_on_grid(grid, path)

    print("\nRunning A*...")
    path, cost, expanded = astar(grid, start, goal)
    if path:
        print(f"Path: {path}\nPath Cost: {cost}\nNodes Expanded: {expanded}")
    print_path_on_grid(grid, path)
import heapq

def load_map(filename):
    """
    Reads a text file map where:
    0 = free cell
    1 = obstacle
    >1 = terrain cost
    """
    grid = []
    with open(filename, "r") as f:
        for line in f:
            grid.append([int(x) for x in line.strip().split()])
    return np.array(grid)



def print_path_on_grid(grid, path):
    display = grid.copy().astype(str)
    for (x, y) in path:
        display[x][y] = "*"
    print("\nFinal Path on Grid:")
    for row in display:
        print(" ".join(row))

from collections import deque
import numpy as np


# -------------------------------
# BFS
# -------------------------------
