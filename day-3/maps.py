from textwrap import dedent

from lib.files import load_file

def format_map(raw_map: str) -> list[list[str]]:
    return [list(line) for line in dedent(raw_map).strip().splitlines()]

ONE_SQUARE_MAPS = [
    format_map("""
        #...#
        .....
        .....
        .....
        #...#
    """),
    format_map("""
        .#..#
        .....
        .....
        .#..#
        .....
    """),
    format_map("""
        .....
        .....
        .##..
        .##..
        .....
    """),
    format_map("""
        #.###
        .##.#
        ##.##
        .#.#.
        .##.#
    """)
]

TWO_SQUARE_MAPS = [
    format_map("""
        #..#
        .##.
        .##.
        #..#
    """),
    format_map("""
        #...#
        .....
        ..#.#
        .....
        #.#.#
    """),
    format_map("""
        #...#..
        .......
        ..#...#
        .......
        #...#..
        .......
        ..#...#
    """),
    format_map("""
        .##..
        .##.#
        .....
        #.##.
        ..##.
    """),
]

FIVE_SQUARE_MAPS = [
    format_map("""
        #.#.#
        .....
        #.#.#
        .....
        #.#.#
    """),
]

THIRTY_SQUARE_MAPS = [
    format_map("""
        #####
        #####
        #####
        #####
        #####
    """),
]