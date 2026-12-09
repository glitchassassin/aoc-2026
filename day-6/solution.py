from dataclasses import dataclass, field
from math import sqrt
from typing import Optional, Self, cast

from lib.files import load_file
from lib.report import report


EXAMPLE = load_file("day-6/example.txt")
PUZZLE_INPUT = load_file("day-6/puzzle-input.txt")

@dataclass(frozen=True)
class Node:
    key: int
    connections: set[Self] = field(default_factory=set[Self], compare=False)

    def __str__(self):
        return f"{self.key}-{",".join((str(c.key) for c in self.connections))}"

def load_grid(instructions: list[str]) -> dict[int, Node]:
    nodes: dict[int, Node] = {}

    def get_node(key: int) -> Node:
        if key not in nodes:
            nodes[key] = Node(key)
        return nodes[key]

    for instruction in instructions:
        from_node_key, to_node_keys = instruction.split("-")
        from_node = get_node(int(from_node_key))
        to_nodes = [get_node(int(key)) for key in to_node_keys.split(",")]
        for node in to_nodes:
            from_node.connections.add(node)
            node.connections.add(from_node)

    return nodes

def plot_grid(nodes: dict[int, Node]) -> list[list[Node]]:
    # calculate grid size
    grid_size = int(sqrt(len(nodes)))
    # find a corner (0,0)
    corner_node = next(n for n in nodes.values() if len(n.connections) == 2)
    grid: list[list[Optional[Node]]] = [
        [None] * grid_size for _ in range(grid_size)
    ]
    grid[0][0] = corner_node
    coordinates: dict[int, tuple[int, int]] = { corner_node.key: (0,0) }
    frontier = list[Node](corner_node.connections)

    # fill the grid
    while len(frontier):
        next_node = frontier.pop(0)
        if next_node.key in coordinates:
            continue
        plotted_connections = [c for c in next_node.connections if c.key in coordinates]
        unplotted_connections = [c for c in next_node.connections if c.key not in coordinates]
        prev_coords = [coordinates[c.key] for c in plotted_connections]
        if len(plotted_connections) == 1:
            [prev_coord] = prev_coords
            next_coord = (prev_coord[0] + 1, prev_coord[1])
            if grid[next_coord[0]][next_coord[1]] is not None:
                next_coord = (prev_coord[0], prev_coord[1] + 1)

        elif len(plotted_connections) == 2:
            next_coord = (max(prev_coords[0][0], prev_coords[1][0]), max(prev_coords[0][1], prev_coords[1][1]))
        else:
            raise ValueError(f"Expected 1-2 plotted connections, found {len(plotted_connections)}")
        grid[next_coord[0]][next_coord[1]] = next_node
        coordinates[next_node.key] = next_coord

        frontier.extend(unplotted_connections)

    # grid is now populated
    return cast(list[list[Node]], grid)

example_grid = plot_grid(load_grid(EXAMPLE))
puzzle_grid = plot_grid(load_grid(PUZZLE_INPUT))

def center(grid: list[list[Node]]) -> Node:
    assert len(grid) % 2 == 1
    center_coord = (len(grid) // 2)
    return grid[center_coord][center_coord]

def rotate(grid: list[list[Node]]) -> list[list[Node]]:
    return cast(list[list[Node]], list(zip(*grid[::-1])))

def flipX(grid: list[list[Node]]) -> list[list[Node]]:
    return list(row[::-1] for row in grid)

def flipY(grid: list[list[Node]]) -> list[list[Node]]:
    return list(grid[::-1])

def find_nodes(grid: list[list[Node]]) -> tuple[tuple[int, int], tuple[int, int], tuple[int, int], tuple[int, int]]:
        for x in range(len(grid)):
            for y in range(len(grid)):
                if grid[x][y].key == 1:
                    node_1 = (x, y)
                if grid[x][y].key == 2:
                    node_2 = (x, y)
                if grid[x][y].key == 3:
                    node_3 = (x, y)
                if grid[x][y].key == 2026:
                    node_2026 = (x, y)

        return (node_1, node_2, node_3, node_2026)

def orient(grid: list[list[Node]]):
    # Target X coordinates: 2 < 1 < 3
    # Target Y coordinates: 1 < 3 < 2

    def test_nodes(node_1: tuple[int, int], node_2: tuple[int, int], node_3: tuple[int, int]) -> bool:
        return node_2[0] < node_1[0] < node_3[0] and node_1[1] < node_3[1] < node_2[1]

    operations = [rotate, flipX, flipY, flipX, flipY] * 4

    for operation in operations:
        n1, n2, n3, _ = find_nodes(grid)
        if test_nodes(n1, n2, n3):
            return grid
        grid = operation(grid)

    raise ValueError("Could not find appropriate rotation")

def get_translation(grid: list[list[Node]]) -> str:
    node_1, _, _, node_2026 = find_nodes(grid)
    return f"{str(47 - node_1[0] + node_2026[0])},{str(30 - node_1[1] + node_2026[1])}"

report(
    "Day 6",
    part_1_example=center(example_grid).key,
    part_1_solution=center(puzzle_grid).key,
    part_2_solution=get_translation(orient(puzzle_grid))
)