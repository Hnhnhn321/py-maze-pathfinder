import unittest
from src.maze import generate_maze, solve_maze


class TestMazePathfinder(unittest.TestCase):
    def test_generated_maze_is_solvable(self):
        grid = generate_maze(11, 11, seed=7)
        start = (1, 1)
        goal = (len(grid) - 2, len(grid[0]) - 2)
        path = solve_maze(grid, start, goal)
        self.assertIsNotNone(path)
        self.assertEqual(path[0], start)
        self.assertEqual(path[-1], goal)

    def test_blocked_goal_returns_none(self):
        grid = [["#", "#", "#"], ["#", " ", "#"], ["#", "#", "#"]]
        self.assertIsNone(solve_maze(grid, (1, 1), (0, 0)))


if __name__ == "__main__":
    unittest.main()
