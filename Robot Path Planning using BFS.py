#  Robot Path Planning using BFS
from collections import deque

grid = [
    ["S", ".", "#", "."],
    [".", ".", "#", "."],
    ["#", ".", ".", "."],
    [".", "#", ".", "G"]
]

start, goal = (0, 0), (3, 3)

queue = deque([[start]])
visited = {start}
moves = [(0, 1), (1, 0), (0, -1), (-1, 0)]
solution = None

while queue:
    path = queue.popleft()
    row, col = path[-1]

    if (row, col) == goal:
        solution = path
        break

    for dr, dc in moves:
        nr, nc = row + dr, col + dc

        if 0 <= nr < 4 and 0 <= nc < 4:
            if grid[nr][nc] != "#" and (nr, nc) not in visited:
                visited.add((nr, nc))
                queue.append(path + [(nr, nc)])

if solution is not None:
    print("Shortest path:", solution)
    print("Total moves:", len(solution) - 1)

    for r, c in solution:
        if grid[r][c] == ".":
            grid[r][c] = "*"

    print("Path on grid:")

    for row in grid:
        print(" ".join(row))
else:
    print("No path found.")