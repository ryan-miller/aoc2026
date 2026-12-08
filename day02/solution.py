from pathlib import Path
from collections import Counter
import sys
assert sys.version_info >= (3, 10), f"Need Python 3.10+, got {sys.version}"

HERE = Path(__file__).parent


def parse(text: str):
    """Turn the raw input into whatever shape the puzzle needs."""
    instruction = list(text)
    print("roygbvroygbv")
    return instruction

def part1(instruction):
    count = stepsBetween("r", instruction[0])
    for curr, nxt in zip(instruction, instruction[1:]):
        count = count + (stepsBetween(curr, nxt))
    return count

def part2(instruction):
    newInstruction = ""
    counts = Counter(instruction)
    print(counts.most_common())

    for i in range(counts['r']):
        newInstruction = newInstruction + "r"
    for i in range(counts['v']):
        newInstruction = newInstruction + "v"
    for i in range(counts['b']):
        newInstruction = newInstruction + "b"
    for i in range(counts['g']):
        newInstruction = newInstruction + "g"
    for i in range(counts['y']):
        newInstruction = newInstruction + "y"
    for i in range(counts['o']):
        newInstruction = newInstruction + "o"

    print(newInstruction)

    count = stepsBetween("r", newInstruction[0])
    for curr, nxt in zip(newInstruction, newInstruction[1:]):
        count = count + (stepsBetween(curr, nxt))
    return count

def stepsBetween(current, next):
    sequence = "roygbvroygbv"
    answers = {}
    answers["rr"] = 6
    answers["ro"] = 1
    answers["ry"] = 2
    answers["rg"] = 3
    answers["rb"] = 4
    answers["rv"] = 5
    answers["oo"] = 6
    answers["oy"] = 1
    answers["og"] = 2
    answers["ob"] = 3
    answers["ov"] = 4
    answers["or"] = 5
    answers["yg"] = 1
    answers["yb"] = 2
    answers["yv"] = 3
    answers["yr"] = 4
    answers["yo"] = 5
    answers["yy"] = 6
    answers["gb"] = 1
    answers["gv"] = 2
    answers["gr"] = 3
    answers["go"] = 4
    answers["gy"] = 5
    answers["gg"] = 6
    answers["bv"] = 1
    answers["br"] = 2
    answers["bo"] = 3
    answers["by"] = 4
    answers["bg"] = 5
    answers["bb"] = 6
    answers["vr"] = 1
    answers["vo"] = 2
    answers["vy"] = 3
    answers["vg"] = 4
    answers["vb"] = 5
    answers["vv"] = 6

    i = current + next
    
    return answers[i]
    
if __name__ == "__main__":
    # Usage: python solution.py          -> runs on input.txt
    #        python solution.py example  -> runs on example.txt
    name = "example.txt" if "example" in sys.argv else "input.txt"
    data = parse((HERE / name).read_text())

    print("Part 1:", part1(data))
    print("Part 2:", part2(data))
