
# Generates 15 edge input files for the problem, printed in the requested format.
# Only inputs are generated (no outputs).

import sys

def build_input(cases):
    """
    cases: list of (n, arr)
    returns: a single input string with t=len(cases)
    """
    out = [str(len(cases))]
    for n, arr in cases:
        assert n == len(arr)
        out.append(str(n))
        out.append(" ".join(map(str, arr)))
    return "\n".join(out)

def main():
    INF = 10**9
    inputs = []

    # Input 1: n=1 minimal boundary
    inputs.append(build_input([
        (1, [0]),
    ]))

    # Input 2: n=2 minimal, extreme values
    inputs.append(build_input([
        (2, [0, INF]),
    ]))

    # Input 3: all equal (cost 0), many duplicates
    inputs.append(build_input([
        (10, [7] * 10),
    ]))

    # Input 4: strictly increasing (should compress to [1,n])
    inputs.append(build_input([
        (10, list(range(10))),
    ]))

    # Input 5: strictly decreasing (should compress to [1,n])
    inputs.append(build_input([
        (10, list(range(9, -1, -1))),
    ]))

    # Input 6: monotone increasing with internal plateaus (tests <= / diff=0 handling)
    inputs.append(build_input([
        (12, [0, 0, 1, 1, 1, 3, 3, 4, 4, 7, 7, 9]),
    ]))

    # Input 7: single mountain (one turning point)
    inputs.append(build_input([
        (9, [1, 2, 3, 5, 8, 5, 3, 2, 1]),
    ]))

    # Input 8: single valley (one turning point)
    inputs.append(build_input([
        (9, [9, 7, 5, 3, 1, 3, 5, 7, 9]),
    ]))

    # Input 9: plateau peak (rising -> flat -> falling), lexicographic tie on plateau
    inputs.append(build_input([
        (8, [1, 3, 6, 6, 6, 4, 2, 0]),
    ]))

    # Input 10: plateau valley (falling -> flat -> rising), lexicographic tie on plateau
    inputs.append(build_input([
        (8, [9, 5, 2, 2, 2, 4, 7, 8]),
    ]))

    # Input 11: duplicates near boundaries (initial & trailing plateaus)
    inputs.append(build_input([
        (10, [5, 5, 5, 6, 7, 7, 7, 7, 3, 3]),
    ]))

    # Input 12: alternating high/low (every interior point is extremum; minimal k = n)
    inputs.append(build_input([
        (11, [0 if i % 2 == 0 else INF for i in range(11)]),
    ]))

    # Input 13: alternation with flats (tests handling of diff=0 amidst frequent turns)
    inputs.append(build_input([
        (12, [0, INF, INF, 0, 0, INF, INF, 0, 0, INF, 0, 0]),
    ]))

    # Input 14: maximum t (t=10000) with tiny n (tests per-test reset and fast I/O)
    # All n=1 so sum n = 10000 (valid)
    t14 = 10000
    out14 = [str(t14)]
    for _ in range(t14):
        out14.append("1")
        out14.append("0")
    inputs.append("\n".join(out14))

    # Input 15: maximum n stress + overflow-prone cost (n=300000 alternating 0/1e9)
    n15 = 300000
    arr15 = [0 if i % 2 == 0 else INF for i in range(n15)]
    inputs.append(build_input([
        (n15, arr15),
    ]))

    # Print in the required labeled format
    sys.stdout.write("**Test Cases: **\n")
    for idx, inp in enumerate(inputs, 1):
        sys.stdout.write(f"Input {idx}:\n")
        sys.stdout.write(inp)
        sys.stdout.write("\n\n")

if __name__ == "__main__":
    main()
