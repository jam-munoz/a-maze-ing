import copy                          # importás copy; después vemos si lo usás
import pytest                        # el framework
from mazegen.directions import Direction
from mazegen.maze import Maze


@pytest.fixture                      # decorador: convierte a `maze` en fixture
def maze() -> Maze:                  # el fixture se llama `maze`
    return Maze(5, 5)                # construye un laberinto 5x5 cada vez


@pytest.mark.parametrize(            # este decorador corre el test N veces
    "direction, dx, dy, opposite",   # nombres de los parámetros que varían
    [                                # lista de tuplas con los valores
        (Direction.NORTH, 0, -1, Direction.SOUTH),
        (Direction.EAST, 1, 0, Direction.WEST),
        (Direction.SOUTH, 0, 1, Direction.NORTH),
        (Direction.WEST, -1, 0, Direction.EAST),
    ],
)
def test_open_wall_all_directions(
    maze: Maze,                      # fixture: pytest lo inyecta
    direction: Direction,            # viene de parametrize
    dx: int,                         # viene de parametrize
    dy: int,                         # viene de parametrize
    opposite: Direction,             # viene de parametrize
) -> None:
    x, y = 2, 2
    nx, ny = x + dx, y + dy
    before_current = maze[y][x]
    before_neighbor = maze[ny][nx]

    maze.open_wall(x, y, direction)  # llamada bajo prueba

    assert maze[y][x] == before_current & ~direction    # ¿se abrió en actual?
    assert maze[ny][nx] == before_neighbor & ~opposite  # ¿se abrió en vecina?


@pytest.mark.parametrize(
    "x, y, direction",
    [
        (0, 0, Direction.NORTH),
        (0, 0, Direction.WEST),
        (4, 0, Direction.NORTH),
        (4, 0, Direction.EAST),
        (0, 4, Direction.SOUTH),
        (0, 4, Direction.WEST),
        (4, 4, Direction.SOUTH),
        (4, 4, Direction.EAST),
    ],
)
def test_open_wall_out_of_bounds(
    maze: Maze, x: int, y: int, direction: Direction
) -> None:
    before = [row[:] for row in maze.grid]
    with pytest.raises(ValueError):
        maze.open_wall(x, y, direction)
    assert maze.grid == before
