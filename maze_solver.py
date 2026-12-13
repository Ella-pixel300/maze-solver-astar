import heapq

# S = start, G = goal, # = wall, . = open cell
MAZE = [
    "S..#......",
    ".#.#.####.",
    ".#...#....",
    ".####..##.",
    "......#...",
    "####.#..#.",
    "...#...##G",
]

# Same maze idea, but the goal is walled off
BLOCKED_MAZE = [
    "S..#..",
    "...#..",
    "...###",
    "...#G.",
]


def find(maze, symbol):
    for r, row in enumerate(maze):
        if symbol in row:
            return (r, row.index(symbol))
    return None


def manhattan(a, b):
    """Heuristic: grid distance ignoring walls."""
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def astar(maze, start, goal):
    """Return the shortest path as a list of cells, or None if unreachable."""
    open_list = [(manhattan(start, goal), 0, start)]
    cost = {start: 0}
    parent = {start: None}

    while open_list:
        _, g, current = heapq.heappop(open_list)

        if current == goal:
            path = []
            while current is not None:
                path.append(current)
                current = parent[current]
            return path[::-1]

        r, c = current
        for nr, nc in [(r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)]:
            inside = 0 <= nr < len(maze) and 0 <= nc < len(maze[0])
            if not inside or maze[nr][nc] == "#":
                continue

            new_cost = g + 1
            neighbour = (nr, nc)
            if neighbour not in cost or new_cost < cost[neighbour]:
                cost[neighbour] = new_cost
                parent[neighbour] = current
                priority = new_cost + manhattan(neighbour, goal)
                heapq.heappush(open_list, (priority, new_cost, neighbour))

    return None


def show(maze, path=()):
    """Print the maze, marking the path with *."""
    for r, row in enumerate(maze):
        line = []
        for c, cell in enumerate(row):
            if (r, c) in path and cell == ".":
                cell = "*"
            line.append(cell)
        print(" ".join(line))


def solve(title, maze):
    print("\n" + title)
    show(maze)
    start, goal = find(maze, "S"), find(maze, "G")
    path = astar(maze, start, goal)

    if path is None:
        print("\nNo path: the goal is unreachable.")
        return

    print("\nShortest path (*):")
    show(maze, set(path))
    print("Steps:", len(path) - 1)


if __name__ == "__main__":
    solve("Maze 1", MAZE)
    solve("Maze 2 (blocked goal)", BLOCKED_MAZE)
  
