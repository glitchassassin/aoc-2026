from collections import Counter

from lib.files import example, load_file, puzzle_input
from lib.report import report

WAYPOINTS = "roygbv" # Repeating

def travel_distance(input: str) -> int:
    distance = 0
    prev_waypoint = WAYPOINTS[0]
    for waypoint in input:
        prev_location = WAYPOINTS.index(prev_waypoint) if prev_waypoint else 0
        next_location = WAYPOINTS.index(waypoint)
        next_distance = next_location - prev_location
        if next_distance <= 0:
            next_distance += len(WAYPOINTS)
        distance += next_distance
        prev_waypoint = waypoint
    return distance

def part1(input: list[str]) -> list[int]:
    return [travel_distance(line) for line in input]

def sort_by_step_distance(input: str) -> str:
    grouped = Counter(input)
    collected = ""
    # iterate backwards through WAYPOINTS, starting with [0]
    for i in range(0, -6, -1):
        collected += grouped[WAYPOINTS[i]] * WAYPOINTS[i]
    return collected

def part2(input: list[str]) -> list[int]:
    sorted_inputs = [sort_by_step_distance(line) for line in input]
    return part1(sorted_inputs)

report(
    "Day 2", 
    part1(load_file("day-2/example.txt")),
    part1(load_file("day-2/puzzle-input.txt")),
    part2(load_file("day-2/example2.txt")),
    part2(load_file("day-2/puzzle-input.txt"))
)