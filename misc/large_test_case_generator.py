
import sys

CHUNK = 10000

def write_values(n, func):
    out = sys.stdout
    first = True
    i = 0
    while i < n:
        j = min(n, i + CHUNK)
        chunk = [str(func(k)) for k in range(i, j)]
        if first:
            out.write(" ".join(chunk))
            first = False
        else:
            out.write(" " + " ".join(chunk))
        i = j
    out.write("\n")

def print_input_header(idx):
    sys.stdout.write(f"Input {idx}:\n")

def print_one_case(n, func):
    sys.stdout.write(f"{n}\n")
    write_values(n, func)

def main():
    out = sys.stdout
    out.write("Test Cases:\n")

    # Input 1: n=max, alternating extremes (worst-case: cannot remove interior points)
    print_input_header(1)
    out.write("1\n")
    n = 300000
    print_one_case(n, lambda i: 0 if (i % 2 == 0) else 10**9)
    out.write("\n")

    # Input 2: n=max, strictly increasing (should compress to endpoints)
    print_input_header(2)
    out.write("1\n")
    n = 300000
    step = 3000
    print_one_case(n, lambda i: i * step)
    out.write("\n")

    # Input 3: n=max, strictly decreasing
    print_input_header(3)
    out.write("1\n")
    n = 300000
    step = 3000
    start = 10**9
    print_one_case(n, lambda i: start - i * step)
    out.write("\n")

    # Input 4: n=max, all equal (cost 0)
    print_input_header(4)
    out.write("1\n")
    n = 300000
    val = 123456789
    print_one_case(n, lambda i, v=val: v)
    out.write("\n")

    # Input 5: n=max, plateau peak: rising -> flat -> falling (lexicographic tie on plateau choice)
    print_input_header(5)
    out.write("1\n")
    n = 300000
    a = 100000
    b = 100000
    c = 100000
    step = 5000
    peak = (a - 1) * step  # 499,995,000
    def f5(i):
        if i < a:
            return i * step
        if i < a + b:
            return peak
        # falling
        j = i - (a + b)
        return peak - j * step
    print_one_case(n, f5)
    out.write("\n")

    # Input 6: n=max, plateau valley: falling -> flat -> rising (lexicographic tie on plateau choice)
    print_input_header(6)
    out.write("1\n")
    n = 300000
    a = 100000
    b = 100000
    c = 100000
    step = 5000
    start = (a - 1) * step  # 499,995,000
    def f6(i):
        if i < a:
            return start - i * step
        if i < a + b:
            return 0
        j = i - (a + b)
        return j * step
    print_one_case(n, f6)
    out.write("\n")

    # Input 7: n=max, sawtooth with flats (stresses handling of diff=0 between sign changes)
    print_input_header(7)
    out.write("1\n")
    n = 300000
    def f7(i):
        r = i % 5
        if r == 0:
            return 0
        if r == 1:
            return 10**9
        if r == 2:
            return 10**9
        if r == 3:
            return 0
        return 0
    print_one_case(n, f7)
    out.write("\n")

    # Input 8: n=max, pseudo-random large values (stress general correctness / overflow)
    print_input_header(8)
    out.write("1\n")
    n = 300000
    mod = 2**64
    a = 6364136223846793005
    c = 1442695040888963407
    state = 1
    def f8(i):
        nonlocal state
        state = (a * state + c) % mod
        return state % (10**9 + 1)
    print_one_case(n, f8)
    out.write("\n")

    # Input 9: t=max, many small cases (sum n = 300k), mixed patterns to stress per-test handling
    print_input_header(9)
    t = 10000
    out.write(f"{t}\n")
    n = 30
    for case in range(t):
        out.write(f"{n}\n")
        typ = case % 5

        if typ == 0:
            # alternating extremes
            out.write(" ".join(str(0 if (i % 2 == 0) else 10**9) for i in range(n)) + "\n")
        elif typ == 1:
            # mostly equal with a late bump
            arr = [7] * n
            arr[-2] = 10**9
            out.write(" ".join(map(str, arr)) + "\n")
        elif typ == 2:
            # small plateau peak inside
            arr = []
            for i in range(n):
                if i < 10:
                    arr.append(i)
                elif i < 20:
                    arr.append(10)
                else:
                    arr.append(30 - i)
            out.write(" ".join(map(str, arr)) + "\n")
        elif typ == 3:
            # monotone with duplicates
            arr = [0] * 10 + [i * 3 for i in range(10)] + [27] * 10
            out.write(" ".join(map(str, arr)) + "\n")
        else:
            # zigzag with zeros
            arr = []
            for i in range(n):
                if i % 3 == 0:
                    arr.append(0)
                elif i % 3 == 1:
                    arr.append(500000000)
                else:
                    arr.append(1)
            out.write(" ".join(map(str, arr)) + "\n")
    out.write("\n")

    # Input 10: mixed: includes n=1 and n=2 edge cases + one huge case with duplicates near boundaries and a single turn
    print_input_header(10)
    out.write("3\n")
    # case 1: n=1
    out.write("1\n")
    out.write("42\n")
    # case 2: n=2
    out.write("2\n")
    out.write(f"0 {10**9}\n")
    # case 3: huge, long initial plateau, long increase, plateau, then decrease
    n = 299997
    A = 50000   # zeros
    B = 100000  # increasing
    C = 50000   # plateau at 400M
    D = n - (A + B + C)  # decreasing (unused directly, but kept for clarity)
    inc_step = 4000
    dec_step = 3000
    plateau_val = 400_000_000

    out.write(f"{n}\n")
    def f10(i):
        if i < A:
            return 0
        if i < A + B:
            j = i - A
            return j * inc_step
        if i < A + B + C:
            return plateau_val
        j = i - (A + B + C)
        return plateau_val - j * dec_step

    write_values(n, f10)

if __name__ == "__main__":
    main()
