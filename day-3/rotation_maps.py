from textwrap import dedent

from lib.files import load_file

def map(raw_map: str) -> list[list[str]]:
    return [list(line) for line in dedent(raw_map).strip().splitlines()]

ROTATED_ONE_SQUARE_MAPS = [
    map("""
        #...#
        .....
        .....
        .....
        #...#
    """),
    map("""
        .#...
        ....#
        .....
        #....
        ...#.
    """),
    map("""
        ..#..
        .....
        #...#
        .....
        ..#..
    """),
    map("""
        ....#..
        .......
        #......
        .......
        ......#
        .......
        ..#....
    """)
]

ROTATED_SIX_SQUARE_MAPS = [
    map("""
        #..#..#
        .......
        .......
        #..#..#
        .......
        .......
        #..#..#
    """),
    map("""
        ..#....
        ....#..
        .#....#
        ...#...
        #....#.
        ..#....
        ....#..
    """),
]

ROTATED_FIVE_SQUARE_MAPS = [
    map("""
        #.###
        .##.#
        ##.##
        .#.#.
        .##.#
    """),
]

ROTATED_ONE_NINETY_SIX_SQUARE_MAPS = [
    map("""
        #######
        #######
        #######
        #######
        #######
        #######
        #######
    """),
]