from lib.files import load_file
from lib.report import report

from .maps import FIVE_SQUARE_MAPS, ONE_SQUARE_MAPS, THIRTY_SQUARE_MAPS, TWO_SQUARE_MAPS, format_map
from .rotation_maps import ROTATED_FIVE_SQUARE_MAPS, ROTATED_ONE_NINETY_SIX_SQUARE_MAPS, ROTATED_ONE_SQUARE_MAPS, ROTATED_SIX_SQUARE_MAPS

PUZZLE_INPUT = format_map("\n".join(load_file("day-3/puzzle-input.txt")))

def check_square(map: list[list[str]], pos: tuple[int, int], dimensions: int, rotation: int=0) -> bool:
    if dimensions < 1 or pos[0] + dimensions >= len(map) or pos[1] + dimensions >= len(map) or rotation > dimensions: 
        return False
    return (
        map[pos[0]][pos[1] + rotation] == "#" and
        map[pos[0] + dimensions - rotation][pos[1]] == "#" and
        map[pos[0] + rotation][pos[1] + dimensions] == "#" and
        map[pos[0] + dimensions][pos[1] + dimensions - rotation] == "#"
    )

def count_squares(map: list[list[str]]) -> int:
    dimensions = len(map)
    squares = 0
    for x in range(dimensions - 1):
        for y in range(dimensions - 1):
            if map[x][y] != "#":
                continue
            max_square_dimensions = max(dimensions - x, dimensions - y)
            for square_dimensions in range(1, max_square_dimensions):
                if check_square(map, (x, y), square_dimensions):
                    squares += 1
    return squares

def count_rotated_squares(map: list[list[str]]) -> int:
    dimensions = len(map)
    squares = 0
    for x in range(dimensions - 1):
        for y in range(dimensions - 1):
            max_square_dimensions = max(dimensions - x, dimensions - y)
            for square_dimensions in range(1, max_square_dimensions):
                for rotation in range(0, square_dimensions):
                    if check_square(map, (x, y), square_dimensions, rotation):
                        squares += 1
    return squares

assert all([count_squares(map) == 1 for map in ONE_SQUARE_MAPS])
assert all([count_squares(map) == 2 for map in TWO_SQUARE_MAPS])
assert all([count_squares(map) == 5 for map in FIVE_SQUARE_MAPS])
assert all([count_squares(map) == 30 for map in THIRTY_SQUARE_MAPS])

assert all([count_rotated_squares(map) == 1 for map in ROTATED_ONE_SQUARE_MAPS])
assert all([count_rotated_squares(map) == 6 for map in ROTATED_SIX_SQUARE_MAPS])
assert all([count_rotated_squares(map) == 5 for map in ROTATED_FIVE_SQUARE_MAPS])
assert all([count_rotated_squares(map) == 196 for map in ROTATED_ONE_NINETY_SIX_SQUARE_MAPS])

report(
    "Day 3",
    part_1_solution=count_squares(PUZZLE_INPUT),
    part_2_solution=count_rotated_squares(PUZZLE_INPUT)
)