
def make_input(cases):
    # cases: list of arrays s
    lines = [str(len(cases))]
    for s in cases:
        lines.append(str(len(s)))
        lines.append(" ".join(map(str, s)))
    return "\n".join(lines)

tests = []

# 1) n=1 boundary
tests.append(make_input([[5]]))

# 2) n=2 boundary (equal pair)
tests.append(make_input([[7, 7]]))

# 3) all equal
tests.append(make_input([[3, 3, 3, 3, 3, 3]]))

# 4) strictly increasing
tests.append(make_input([[1, 2, 3, 4, 5, 6]]))

# 5) strictly decreasing
tests.append(make_input([[6, 5, 4, 3, 2, 1]]))

# 6) single mountain (one peak)
tests.append(make_input([[1, 2, 4, 7, 5, 3, 0]]))

# 7) single valley (one trough)
tests.append(make_input([[7, 5, 3, 0, 2, 4, 6]]))

# 8) plateau peak: rising -> flat -> falling (lexicographic choice within plateau)
tests.append(make_input([[1, 3, 5, 5, 5, 4, 2, 0]]))

# 9) plateau valley: falling -> flat -> rising (lexicographic choice within plateau)
tests.append(make_input([[6, 4, 1, 1, 1, 2, 5, 7]]))

# 10) monotone non-decreasing with duplicates throughout (should compress to endpoints)
tests.append(make_input([[0, 0, 1, 1, 2, 2, 3, 3, 3]]))

# 11) duplicates near start boundary
tests.append(make_input([[4, 4, 4, 6, 7, 8, 9, 10]]))

# 12) duplicates near end boundary
tests.append(make_input([[10, 9, 8, 7, 6, 4, 4, 4]]))

# 13) alternating extremes (many turning points; minimal k often equals n)
tests.append(make_input([[0, 10**9, 0, 10**9, 0, 10**9, 0, 10**9, 0]]))

# 14) alternation with flats (stresses diff=0 handling)
tests.append(make_input([[0, 10**9, 10**9, 0, 0, 10**9, 10**9, 0, 0, 10**9]]))

# 15) multi-test input in one file (stresses handling of t>1 + resets)
tests.append(make_input([
    [2],                 # n=1
    [1, 3],              # n=2
    [5, 5, 5, 5],        # all equal
    [2, 2, 9, 1, 1, 7]   # mixed with duplicates + turns
]))

print("Test Cases:")
for i, inp in enumerate(tests, 1):
    print(f"Input {i}:")
    print(inp)
    if i != len(tests):
        print()
