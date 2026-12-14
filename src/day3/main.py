from pathlib import Path
from collections import defaultdict

def main():
    inputPath = Path(__file__).parent / "input.txt"
    
    trees = set()
    rows = defaultdict(list)
    count1 = 0
    count2 = 0
    
    with open(inputPath, mode="r", encoding="utf-8") as file:
        for y, line in enumerate(file):
            for x, c in enumerate(line.strip()):
                if c == "#":
                    trees.add((x,y))
                    rows[y].append(x)
    
    count1 = find_all_squares(trees, rows)
    count2 = find_all_squares_rot(trees)
                    
    print(f"Es gibt {count1} unrotierte Quadrate.")
    print(f"Es gibt {count2} Quadrate, einschließlich aller rotierten Quadrate.")
    
def find_all_squares_rot(trees: set) -> int:
    count = 0
    
    for x1, y1 in trees: # A
        for x2, y2 in trees: # B
            dx = x2 - x1
            dy = y2 - y1
            
            c = (x1 - dy, y1 + dx)
            d = (x2 - dy, y2 + dx)
            
            if dx > 0 and dy >= 0 and c in trees and d in trees:
                count+=1
            
    return count
            ## berechnen dann C mit x3 = x1 - dy, y3 = y1 + dx sowie D mit x4 = x2 - dy, y4 = y2 + dx --> wir haben beim Drehen zwei Richtungen --> doppelt so viele Ergebnisse --> drehrichtung begrenzen?
    
def find_all_squares(trees: set, rows: dict) -> int:
    count = 0
    
    for x1, y1 in trees:
            for x2 in rows[y1]:
                if x2 > x1:
                    d = x2 - x1
                    if (x1, y1 + d) in trees and (x2, y1 + d) in trees:
                        count += 1
    
    return count

if __name__ == "__main__":
    main()