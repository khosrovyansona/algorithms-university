from collections import deque

def bfs_grid(grid, start, finish):
    rows = len(grid)
    cols = len(grid[0])
    queue = deque([(start[0], start[1], 0)])
    visited = {start}
    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

    while queue:
        row, col, distance = queue.popleft()
        if (row, col) == finish:
            return distance

        for dr, dc in directions:
            nr = row + dr
            nc = col + dc
            cell = (nr, nc)
            if (0 <= nr < rows and 0 <= nc < cols
                    and grid[nr][nc] == 0 and cell not in visited):
                visited.add(cell)
                queue.append((nr, nc, distance + 1))
    return -1

# 0 is an empty cell, 1 is a wall.
grid = [
    [0, 0, 0, 1],
    [1, 0, 0, 1],
    [0, 0, 0, 0],
    [0, 1, 1, 0]
]
print("Shortest distance:", bfs_grid(grid, (0, 0), (3, 3)))
