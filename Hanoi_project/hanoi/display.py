def _cell(size, width):
    """Return one row of one peg: a disk of the given size, or just the peg pole if size is 0."""
    if size == 0:
        return "|".center(width)
    return ("#" * (2 * size - 1)).center(width)

def draw(pegs, n):
    width = 2 * n + 1

    # Draw from the top level down to the bottom level
    for level in range(n - 1, -1, -1):
        row = []
        for name in ("A", "B", "C"):
            peg = pegs[name]
            size = peg[level] if level < len(peg) else 0
            row.append(_cell(size, width))
        print("  ".join(row))

    # Peg labels under the pegs
    print("  ".join(name.center(width) for name in ("A", "B", "C")))
    print()