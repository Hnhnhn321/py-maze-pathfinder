"""Maze generator and BFS shortest-path solver on a 2D grid."""

import random
from collections import deque

Coord = tuple[int, int]


def generate_maze(width: int, height: int, seed: int | None = None) -> list[list[str]]:
    """Generate an odd-dimensioned ASCII maze ('#' wall, ' ' open)."""
    w = width if width % 2 == 1 else width + 1
    h = height if height % 2 == 1 else height + 1
    rng = random.Random(seed)
    grid = [["#"] * w for _ in range(h)]

    def carve(r: int, c: int) -> None:
        grid[r][c] = " "
        dirs = [(-2, 0), (2, 0), (0, -2), (0, 2)]
        rng.shuffle(dirs)
        for dr, dc in dirs:
            nr, nc = r + dr, c + dc
            if 1 <= nr < h - 1 and 1 <= nc < w - 1 and grid[nr][nc] == "#":
                grid[r + dr // 2][c + dc // 2] = " "
                carve(nr, nc)

    carve(1, 1)
    return grid


def solve_maze(grid: list[list[str]], start: Coord, goal: Coord) -> list[Coord] | None:
    """Find the shortest path from start to goal using Breadth-First Search."""
    rows, cols = len(grid), len(grid[0])
    if grid[start[0]][start[1]] == "#" or grid[goal[0]][goal[1]] == "#":
        return None
    queue: deque[Coord] = deque([start])
    parent: dict[Coord, Coord | None] = {start: None}

    while queue:
        r, c = queue.popleft()
        if (r, c) == goal:
            path: list[Coord] = []
            cur: Coord | None = goal
            while cur is not None:
                path.append(cur)
                cur = parent[cur]
            return list(reversed(path))
        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != "#" and (nr, nc) not in parent:
                parent[(nr, nc)] = (r, c)
                queue.append((nr, nc))
    return None


def render_maze(grid: list[list[str]], path: list[Coord] | None = None) -> str:
    """Render maze grid and optional solution path as ASCII art."""
    canvas = [row[:] for row in grid]
    for r, c in path or ():
        canvas[r][c] = "."
    return "\n".join("".join(row) for row in canvas)
