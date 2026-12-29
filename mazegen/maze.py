from collections.abc import Iterator
from mazegen.directions import Direction, DIRECTIONS

class Maze:
    def __init__(self, width: int, height: int):
        if width <= 0 or height <= 0:
            raise ValueError("Maze dimensions must be positive")
        self.width = width
        self.height = height
        self.grid = [[0xF] * self.width for _ in range(self.height)]

    def __getitem__(self, item: int) -> list[int]:
        return self.grid[item]

    def __iter__(self) -> Iterator[list[int]]:
        return iter(self.grid)

    def open_wall(self, x: int, y: int, direction: Direction | int) -> None:
        """Open a wall between (x, y) and its neighbor in the given direction.

        Args:
            x: Column index of the cell.
            y: Row index of the cell.
            direction: Direction to open, as a Direction member or its int value.

        Raises:
            ValueError: If (x, y) is out of bounds, the direction is not valid,
                or the neighbor cell falls outside the maze.
        """
        if not (0 <= x < self.width and 0 <= y < self.height):
            raise ValueError("Cell coordinates out of bounds")

        try:
            direction = Direction(direction)
        except (ValueError, TypeError):
            raise ValueError(f"Invalid direction: {direction}") from None

        dx, dy, opposite = DIRECTIONS[direction]

        nx = x + dx
        ny = y + dy

        if not (0 <= nx < self.width and 0 <= ny < self.height):
            raise ValueError("Cannot open a wall outside the maze")

        self.grid[y][x] &= ~direction
        self.grid[ny][nx] &= ~opposite
