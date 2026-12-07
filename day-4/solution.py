from itertools import batched, zip_longest

from lib.files import load_file
from lib.report import report


EXAMPLE_BARCODES = load_file("day-4/example.txt")
EXAMPLE_BARCODE = "".join(load_file("day-4/example2.txt"))
PUZZLE_INPUT = load_file("day-4/puzzle-input.txt")
PUZZLE_INPUT_2 = "".join(PUZZLE_INPUT)

COLORS = list("roygbv")

def barcodes_match(target_barcode: str, generated_barcode: str) -> bool:
    for (target, generated) in zip(target_barcode, generated_barcode):
        if target != "?" and target != generated:
            return False
    return True

def generate_barcode(pattern: str, length: int) -> str:
    return (pattern * ((length // len(pattern)) + 1))[:length]

assert generate_barcode("rgb", 10) == EXAMPLE_BARCODES[0]
assert barcodes_match(EXAMPLE_BARCODES[0], generate_barcode("rgb", 10))

def generate_pattern(target_barcode: str):
    for pattern_length in range(1, len(target_barcode) + 1):
        for stack in zip_longest(*batched(target_barcode, pattern_length), fillvalue="?"):
            colors = len(set("".join("".join(s) for s in stack if s != "?")))
            if colors > 1:
                break
        else:
            # No conflicts in this pattern length
            return pattern_length

    raise ValueError(f"No pattern found for target barcode {target_barcode}")

assert generate_pattern(EXAMPLE_BARCODES[0]) == 3
assert generate_pattern(EXAMPLE_BARCODES[1]) == 2
assert generate_pattern(EXAMPLE_BARCODES[2]) == 5
assert generate_pattern(EXAMPLE_BARCODES[3]) == 4
assert generate_pattern(EXAMPLE_BARCODES[4]) == 1
assert generate_pattern(EXAMPLE_BARCODES[5]) == 1

def calculate_total_instructions(barcode_list: list[str]) -> int:
    return sum(generate_pattern(barcode) for barcode in barcode_list)

assert calculate_total_instructions(EXAMPLE_BARCODES) == 16
assert calculate_total_instructions(PUZZLE_INPUT) == 8073

report(
    "Day 4",
    part_1_example=calculate_total_instructions(EXAMPLE_BARCODES),
    part_1_solution=calculate_total_instructions(PUZZLE_INPUT),
    part_2_example=generate_pattern(EXAMPLE_BARCODE),
    part_2_solution=generate_pattern(PUZZLE_INPUT_2)
)