from pathlib import Path
from collections import Counter
import math

def main():
    input_path = Path(__file__).parent / "input.txt"
    input_list = getInputList(input_path)
    
    most_common_three_ids = getThreeMostCommonIDs(input_list)
    least_common_three_ids = getThreeLeastCommonIDs(input_list)
    
    if len(most_common_three_ids) != 3 and len(least_common_three_ids) != 3:
        return False
    
    print(f"Most common three ids: {math.prod(most_common_three_ids)}")
    print(f"Least common three ids: {math.prod(least_common_three_ids)}")
     
    
def getInputList(fn : Path) -> list:
    newList = []
    with open(fn, mode="r", encoding="utf-8") as file:
        for line in file:
            val = line.rstrip("\r\n")
            newList.append(val)
    return newList
    
def getThreeMostCommonIDs(inputList : list) -> list:
    # idMap = {}
    
    # for id in inputList:
    #     key = int(id)
    #     idMap[key] = idMap.get(key, 0) + 1
        
    # return sorted(idMap, key=idMap.get, reverse=True)[:3]
    
    top_three_tuples = Counter(inputList).most_common(3)
    
    top_three_ids = [int(id_str) for id_str, count in top_three_tuples]
    
    return top_three_ids
        
def getThreeLeastCommonIDs(inputList : list) -> list:
    
    tuples_count = Counter(inputList)
    
    least_three_ids = [int(id_str) for id_str in sorted(tuples_count, key=tuples_count.get)[:3]]
    
    return least_three_ids

if __name__ == "__main__":
    main()