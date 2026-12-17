from pathlib import Path


def main():
    filePath = Path(__file__).parent / "input.txt"
    
    with open(filePath, mode="r", encoding="utf-8") as file:
        inputList = file.read().split(" ")
    
    buttons = {
        inputList[0]: lambda n: int(str(n).replace("1", "9")),
        inputList[1]: lambda n: n * 5,
        inputList[2]: lambda n: n // 3,
        inputList[3]: lambda n: int(str(n) + "2") if n != 0 else 2,
        inputList[4]: lambda n: int(str(n).replace("0", "8")),
        inputList[5]: lambda n: n * 7,
        inputList[6]: lambda n: n // 10,
        inputList[7]: lambda n: int(oct(n)[2:]),
        inputList[8]: lambda n: int(str(n) + "9") if n != 0 else 9,
    }
    
    total1 = get_sum_of_reachable_numbers_within_presses(3, buttons)
    total2 = get_sum_of_any_reachable_numbers(buttons)
        
    print(f"Teil1: {total1}")
    print(f"Teil2: {total2}")
    

def get_sum_of_any_reachable_numbers(buttons: dict) -> int:
    frontier = {0}
    reached = {0}
    
    while frontier:
        next_frontier = set()
        for current in frontier:
            for operation in buttons.values():
                res = operation(current)
                if 0 <= res < 10000 and res not in reached:
                    next_frontier.add(res)
        reached.update(next_frontier)
        frontier = next_frontier
    
    return sum(reached)

def get_sum_of_reachable_numbers_within_presses(presses: int, buttons: dict) -> int:
    frontier = {0}
    reached = {0}
    
    for _ in range(presses):
        next_frontier = set()
        for current in frontier:
            for operation in buttons.values():
                next_frontier.add(operation(current))
        reached.update(next_frontier)
        frontier = next_frontier
    
    return sum(reached)

if __name__ == "__main__":
    main()