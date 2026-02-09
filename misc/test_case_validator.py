
import sys
import re

INT_RE = re.compile(r"^[0-9]+$")

def parse_nonneg_ints_from_line(line: str, expected_count: int = None):
    # Enforce line-based structure: no empty lines.
    # Allow arbitrary whitespace separation (spaces/tabs), but no other characters.
    if line == "":
        return None
    parts = line.strip().split()
    if not parts:
        return None
    if expected_count is not None and len(parts) != expected_count:
        return None
    vals = []
    for tok in parts:
        if not INT_RE.fullmatch(tok):
            return None
        try:
            vals.append(int(tok))
        except Exception:
            return None
    return vals

def main():
    data = sys.stdin.read()
    lines = data.splitlines()

    if not lines:
        print("False")
        return

    # Disallow empty lines anywhere (problem states fixed line structure)
    for ln in lines:
        if ln == "":
            print("False")
            return

    t_vals = parse_nonneg_ints_from_line(lines[0], expected_count=1)
    if t_vals is None:
        print("False")
        return
    t = t_vals[0]
    if not (1 <= t <= 10_000):
        print("False")
        return

    # Must be exactly 1 + 2*t lines: t line + (n line + array line) per test case
    if len(lines) != 1 + 2 * t:
        print("False")
        return

    total_n = 0
    line_idx = 1
    for _ in range(t):
        n_vals = parse_nonneg_ints_from_line(lines[line_idx], expected_count=1)
        if n_vals is None:
            print("False")
            return
        n = n_vals[0]
        if not (1 <= n <= 300_000):
            print("False")
            return
        total_n += n
        if total_n > 300_000:
            print("False")
            return

        s_vals = parse_nonneg_ints_from_line(lines[line_idx + 1], expected_count=n)
        if s_vals is None:
            print("False")
            return
        for x in s_vals:
            if not (0 <= x <= 1_000_000_000):
                print("False")
                return

        line_idx += 2

    print("True")

if __name__ == "__main__":
    main()
