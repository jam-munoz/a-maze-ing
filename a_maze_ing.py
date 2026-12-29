from mazegen.maze import Maze
from mazegen.directions import Direction


def main() -> None:
    maze = Maze(4, 4)
    maze.open_wall(0, 0, Direction.EAST)
    for row in maze:
        print(row)


if __name__ == '__main__':
    main()
