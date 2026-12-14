from pathlib import Path
import itertools
from assets.read_from_file import getInputListByLines


def main():
    
    inputPath = Path(__file__).parent / "input.txt"    
    inputList = getInputListByLines(inputPath)
    inputArray = "".join(itertools.chain.from_iterable(inputList))
    
    total_sum1 = 0
    total_sum2 = 0
    
    for code in inputList:
        total_sum1 += find_fewest_instructions(code)
        
    total_sum2 = find_fewest_instructions(inputArray)
    
    print(f"Es braucht insgesamt {total_sum1} Instruktionen für den Drucker für die einzelnen Barcodes.")
    print(f"Es braucht {total_sum2} Instruktionen für den Drucker.")              
        
def find_fewest_instructions(code : str) -> int:
    length = len(code)
            
    for n in range(1, length + 1):
        valid = True
        for offset in range(n):
            chars = set(code[offset::n])
            chars.discard("?")
            if len(chars) > 1:
                valid = False
                break
        
        if valid:
            return n
        
    return length
        
    
        

if __name__ == "__main__":
    main()