from pathlib import Path
from collections import Counter

from assets.read_from_file import getInputString

def main():
    
    input_path = Path(__file__).parent / "input.txt"
    input_str = getInputString(input_path)
    
    color_values = {
        "r" : 1,
        "o" : 2,
        "y" : 3,
        "g" : 4,
        "b" : 5,
        "v" : 6
    }
    
    print("Basic program:")
    printDistOfProgram(color_values, input_str)
    
    new_program = rearrangeProgram(color_values, input_str)
    
    print("Rearranged program:")
    printDistOfProgram(color_values, new_program)
    
    
def rearrangeProgram(color_vals: dict, input_str: str) -> str:
    
    count_vals = Counter(input_str)
    sorted_keys = sorted(
        count_vals, 
        key=lambda k: (k == "r", color_vals[k]),
        reverse=True
    )
    
    print(sorted_keys)
    
    result = []
    
    for c in sorted_keys:
        result.extend([c] * count_vals[c])
    
    return result
    

def printDistOfProgram(color_vals: dict, input_str: str):
    dist = 0
        
    if len(input_str) == 0:
        return 0
    
    prev = color_vals["r"] ## inital start value
    
    for c in input_str:
        curr = color_vals[c]
        if (prev == curr):
            dist += 6
        elif (curr > prev):
            dist += abs(curr - prev)
        elif (curr < prev):
            dist += 6 - abs(curr - prev)
        prev = curr
    
    print(f"The robot has travelled a distance of {dist}")

if __name__ == "__main__":
    main()