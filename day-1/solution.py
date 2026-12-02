from collections import Counter

from lib.files import example, puzzle_input

def part1(lines: list[str]) -> int:
    total = 1
    for (i, _) in Counter(lines).most_common(3):
        total *= int(i)
    return total

def part2(lines: list[str]) -> int:
    total = 1
    for (i, _) in Counter(lines).most_common()[:-4:-1]:
        total *= int(i)
    return total

print("Part 1: Example", part1(example("day-1")))
print("Part 1: Solution", part1(puzzle_input("day-1")))

print("Part 2: Example", part2(example("day-1")))
print("Part 2: Solution", part2(puzzle_input("day-1")))