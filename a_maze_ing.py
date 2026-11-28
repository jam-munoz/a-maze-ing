from src.maze import Maze
from src.directions import Direction

if __name__ == '__main__':
    maze = Maze(4, 4)
    maze.open_wall(0, 0, Direction.EAST)
    for row in maze:
        print(row)
