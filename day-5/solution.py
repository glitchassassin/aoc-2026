from dataclasses import dataclass
from functools import reduce
from itertools import chain, combinations, combinations_with_replacement, product
import re
from typing import Iterable, Protocol
from lib.files import load_file
from lib.report import report


EXAMPLE_PUZZLE_INPUT = load_file("day-5/example.txt")[0]
PUZZLE_INPUT = load_file("day-5/puzzle-input.txt")[0]

class Operation(Protocol):
    def apply(self, current_value: str) -> str: ...

@dataclass
class Append:
    value: str

    def apply(self, current_value: str) -> str:
        if current_value == "0":
            return self.value
        return current_value + self.value

assert Append("3").apply("0") == "3"
assert Append("3").apply("3") == "33"

@dataclass
class Multiply:
    value: str

    def apply(self, current_value: str) -> str:
        return str(int(current_value) * int(self.value))

assert Multiply("11").apply("0") == "0"
assert Multiply("11").apply("123") == "1353"

@dataclass
class Divide:
    value: str

    def apply(self, current_value: str) -> str:
        return str(int(current_value) // int(self.value))

assert Divide("7").apply("118") == "16"
assert Divide("7").apply("16") == "2"

@dataclass
class Replace:
    target: str
    replacement: str

    def apply(self, current_value: str) -> str:
        return current_value.replace(self.target, self.replacement)

assert Replace("1", "8").apply("101") == "808"
assert Replace("0", "8").apply("0") == "8"

@dataclass
class Octal:

    def apply(self, current_value: str) -> str:
        return f"{int(current_value):o}"

assert Octal().apply("123") == "173"
assert Octal().apply("173") == "255"


@dataclass
class Backspace:

    def apply(self, current_value: str) -> str:
        if len(current_value) == 1:
            return "0"
        return current_value[:-1]

assert Backspace().apply("26") == "2"
assert Backspace().apply("2") == "0"

def load_operations(definitions: str) -> list[Operation]:
    operations = []
    for definition in re.findall(r"\[(.*?)\]", definitions):
        if value := re.fullmatch(r"(\d)", definition):
            operations.append(Append(value.group(1)))
        elif value := re.fullmatch(r"\*(\d)", definition):
            operations.append(Multiply(value.group(1)))
        elif value := re.fullmatch(r"/(\d)", definition):
            operations.append(Divide(value.group(1)))
        elif value := re.fullmatch(r"(\d)->(\d)", definition):
            operations.append(Replace(value.group(1), value.group(2)))
        elif value := re.fullmatch(r"oct", definition):
            operations.append(Octal())
        elif value := re.fullmatch(r"bksp", definition):
            operations.append(Backspace())
    return operations

def apply_operation(current_value: str, operation: Operation) -> str:
    return operation.apply(current_value)

assert reduce(apply_operation, [Append("9"), Octal(), Divide("2")], "0") == "5"

def apply_chain(operations: Iterable[Operation]):
    return reduce(apply_operation, operations, "0")

def part_1_solution(input: str) -> int:
    operations = load_operations(input)


    assert any(isinstance(c[0], Append) and isinstance(c[1], Octal) and isinstance(c[2], Divide) for c in product(operations, repeat=3))

    outputs = set()
    for seq in chain(*[product(operations, repeat=i) for i in range(1, 4)]):
        output = int(apply_chain(seq))
        if output not in outputs:
            outputs.add(output)
    
    return sum(outputs)

def part_2_solution(input: str) -> int:
    operations = load_operations(input)
    outputs = set()

    frontier = [[o] for o in operations]

    while len(frontier):
        current = frontier.pop()
        for candidate in ([*current, o] for o in operations):
            output = int(apply_chain(candidate))
            if output <= 9999 and output not in outputs:
                outputs.add(output)
                frontier.insert(0, candidate)

    return sum(outputs)

report(
    "Day 5",
    part_1_example=part_1_solution(EXAMPLE_PUZZLE_INPUT),
    part_1_solution=part_1_solution(PUZZLE_INPUT),
    part_2_example=part_2_solution(EXAMPLE_PUZZLE_INPUT),
    part_2_solution=part_2_solution(PUZZLE_INPUT),
)