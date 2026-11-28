from enum import IntEnum


class Direction(IntEnum):
    NORTH = 0x1
    EAST = 0x2
    SOUTH = 0x4
    WEST = 0x8


DIRECTIONS = {
    Direction.NORTH: (0, -1, Direction.SOUTH),
    Direction.EAST: (1, 0, Direction.WEST),
    Direction.SOUTH: (0, 1, Direction.NORTH),
    Direction.WEST: (-1, 0, Direction.EAST),
}
