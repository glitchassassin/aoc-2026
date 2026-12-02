def load_file(path: str) -> list[str]:
    with open(path, "r") as f:
        return [line.strip() for line in f.readlines()]

def example(subfolder: str) -> list[str]:
    return load_file(f"{subfolder}/example.txt")
    
def puzzle_input(subfolder: str) -> list[str]:
    return load_file(f"{subfolder}/puzzle-input.txt")