# Group B - Assignment 2: Maze Solving using DFS
maze = [
    ["S", ".", ".", "#"],
    [".", "#", ".", "."],
    [".", ".", "#", "#"],
    ["#", ".", ".", "G"]
]

rows, cols = len(maze), len(maze[0])
visited = set()
path = []

def dfs(row, col):
    if not (0 <= row < rows and 0 <= col < cols):
        return False

    if maze[row][col] == "#" or (row, col) in visited:
        return False

    visited.add((row, col))
    path.append((row, col))
    print("Visiting:", (row, col))

    if maze[row][col] == "G":
        return True

    for dr, dc in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
        if dfs(row + dr, col + dc):
            return True

    print("Backtracking from:", (row, col))
    path.pop()
    return False

if dfs(0, 0):
    print("Path found:", path)
    print("Total moves:", len(path) - 1)

    for row, col in path:
        if maze[row][col] == ".":
            maze[row][col] = "*"

    print("Final maze:")

    for row in maze:
        print(" ".join(row))
else:
    print("No path found.")