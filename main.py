"""Generate and solve a sample ASCII maze."""

from src.maze import generate_maze, render_maze, solve_maze


def main() -> None:
    grid = generate_maze(15, 9, seed=42)
    start = (1, 1)
    goal = (len(grid) - 2, len(grid[0]) - 2)
    path = solve_maze(grid, start, goal)
    print(render_maze(grid, path))
    print(f"Path length: {len(path) if path else 0}")


if __name__ == "__main__":
    main()
