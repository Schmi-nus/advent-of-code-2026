from pathlib import Path

def getInputListByLines(fn : Path) -> list:
    newList = []
    with open(fn, mode="r", encoding="utf-8") as file:
        for line in file:
            val = line.rstrip("\r\n")
            newList.append(val)
    return newList

def getInputString(fn : Path) -> str:
    
    with open(fn, mode="r", encoding="utf-8") as file:
        inputArray = file.read().split()[0]
    
    return str(inputArray)