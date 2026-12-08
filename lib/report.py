from typing import Optional


COLOR_RED = "\033[31m"
COLOR_GREEN = "\033[32m\033[1m"
COLOR_YELLOW = "\033[33m\033[1m"
COLOR_BLUE = "\033[34m"
COLOR_MAGENTA = "\033[35m"
COLOR_CYAN = "\033[36m\033[1m"
COLOR_RESET = "\033[0m"

def cyan(text: str) -> str:
    return COLOR_CYAN + text + COLOR_RESET
def yellow(text: str) -> str:
    return COLOR_YELLOW + text + COLOR_RESET
def green(text: str) -> str:
    return COLOR_GREEN + text + COLOR_RESET

def report(day: str, part_1_example: Optional[str|int]=None, part_1_solution: Optional[str|int]=None, part_2_example: Optional[str|int]=None, part_2_solution: Optional[str|int]=None):
    print(cyan(f"-=<( {day} )>=-\n"))
    if part_1_example is not None or part_1_solution is not None:
        print(green("Part 1"))
    if part_1_example is not None:
        print(yellow("  Example:"), part_1_example)
    if part_1_solution is not None:
        print(yellow("  Solution:"), part_1_solution)
    if part_2_example is not None or part_2_solution is not None:
        print(green("\nPart 2"))
    if part_2_example is not None:
        print(yellow("  Example:"), part_2_example)
    if part_2_solution is not None:
        print(yellow("  Solution:"), part_2_solution)
