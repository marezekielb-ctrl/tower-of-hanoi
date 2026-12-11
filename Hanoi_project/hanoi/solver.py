def solve(n, source, target, spare, moves):
    if n == 0:
        return
    solve(n - 1, source, spare, target, moves)
    moves.append((source, target))
    solve(n - 1, spare, target, source, moves)

def count_moves(n):
    if n == 0:
        return 0
    return 2 * count_moves(n - 1) + 1