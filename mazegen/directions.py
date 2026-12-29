from enum import IntEnum


class Direction(IntEnum):
    NORTH = 0b0001
    EAST = 0b0010
    SOUTH = 0b0100
    WEST = 0b1000


DIRECTIONS = {
    Direction.NORTH: (0, -1, Direction.SOUTH),
    Direction.EAST: (1, 0, Direction.WEST),
    Direction.SOUTH: (0, 1, Direction.NORTH),
    Direction.WEST: (-1, 0, Direction.EAST),
}
