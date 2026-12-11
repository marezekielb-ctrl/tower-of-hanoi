def new_game(n):
    return {"A": list(range(n, 0, -1)), "B": [], "C": []}

def is_valid_move(pegs, source, target):
    if not pegs[source]:
        return False
    if pegs[target] and pegs[target][-1] < pegs[source][-1]:
        return False
    return True

def move_disk(pegs, source, target):
    pegs[target].append(pegs[source].pop())

def has_won(pegs, n):
    return len(pegs["C"]) == n