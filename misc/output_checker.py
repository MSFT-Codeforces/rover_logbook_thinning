
import os
from typing import List, Tuple, Optional


def _tokenize_ws(text: str) -> List[str]:
    # For input parsing: allow any whitespace.
    return text.split()


def _is_strict_int_token(tok: str) -> bool:
    # Output tokens must be standard base-10 integers with optional leading '-'.
    if tok == "":
        return False
    if tok[0] == "-":
        return len(tok) > 1 and tok[1:].isdigit()
    return tok.isdigit()


def _parse_strict_int(tok: str, ctx: str) -> Tuple[Optional[int], Optional[str]]:
    if not _is_strict_int_token(tok):
        return None, f"{ctx}: expected integer token, got {tok!r}"
    try:
        return int(tok), None
    except Exception:
        return None, f"{ctx}: cannot parse integer token {tok!r}"


def _split_strict_space_separated(line: str, ctx: str) -> Tuple[Optional[List[str]], Optional[str]]:
    # Enforce: no leading/trailing spaces, tokens separated by single spaces, no tabs.
    if "\t" in line:
        return None, f"{ctx}: tab character is not allowed"
    if line == "":
        return None, f"{ctx}: empty line is not allowed"
    if line[0] == " " or line[-1] == " ":
        return None, f"{ctx}: leading/trailing spaces are not allowed"
    if "  " in line:
        return None, f"{ctx}: multiple consecutive spaces are not allowed"
    return line.split(" "), None


def _cost_from_values(vals: List[int]) -> int:
    total = 0
    for i in range(len(vals) - 1):
        total += abs(vals[i] - vals[i + 1])
    return total


def check(input_text: str, output_text: str) -> Tuple[bool, str]:
    # ---- Parse input (whitespace-flexible) ----
    itoks = _tokenize_ws(input_text)
    if not itoks:
        return False, "Input: empty"
    p = 0

    def next_int_input(ctx: str) -> Tuple[Optional[int], Optional[str]]:
        nonlocal p
        if p >= len(itoks):
            return None, f"Input: unexpected EOF while reading {ctx}"
        tok = itoks[p]
        p += 1
        try:
            return int(tok), None
        except Exception:
            return None, f"Input: expected integer for {ctx}, got {tok!r}"

    t, err = next_int_input("t")
    if err:
        return False, err
    if t is None or t < 1:
        return False, f"Input: invalid t={t}"

    cases = []
    for case_idx in range(1, t + 1):
        n, err = next_int_input(f"n (case {case_idx})")
        if err:
            return False, err
        if n is None or n < 1:
            return False, f"Input: case {case_idx}: invalid n={n}"
        s = []
        for j in range(n):
            v, err = next_int_input(f"s[{j+1}] (case {case_idx})")
            if err:
                return False, err
            s.append(v)
        cases.append((n, s))

    # ---- Parse output (strict line format) ----
    # Allow a single trailing newline, but no extra blank lines.
    out_lines = output_text.splitlines()
    # Detect illegal trailing extra blank lines (e.g., ending with "\n\n" -> last line = "").
    if len(out_lines) > 0 and out_lines[-1] == "":
        return False, "Output: extra blank line at end (only a single trailing newline is allowed)"

    expected_lines = 2 * t
    if len(out_lines) != expected_lines:
        return False, f"Output: expected exactly {expected_lines} lines (2 per test case), got {len(out_lines)}"

    line_no = 0
    for case_idx, (n, s) in enumerate(cases, start=1):
        # Line with k
        line_no += 1
        k_line = out_lines[line_no - 1]
        toks, err = _split_strict_space_separated(k_line, f"Output line {line_no} (case {case_idx}, k)")
        if err:
            return False, err
        if toks is None:
            return False, f"Output line {line_no} (case {case_idx}, k): cannot parse"
        if len(toks) != 1:
            return False, f"Case {case_idx}: expected 1 token on line {line_no} for k, got {len(toks)}"
        k, err = _parse_strict_int(toks[0], f"Output line {line_no} (case {case_idx}, k)")
        if err:
            return False, err
        if k is None:
            return False, f"Case {case_idx}: could not read k"
        if k < 1:
            return False, f"Case {case_idx}: k must be >= 1, got {k}"
        if k > n:
            return False, f"Case {case_idx}: k must be <= n={n}, got {k}"

        # Line with indices
        line_no += 1
        idx_line = out_lines[line_no - 1]
        toks, err = _split_strict_space_separated(idx_line, f"Output line {line_no} (case {case_idx}, indices)")
        if err:
            return False, err
        if toks is None:
            return False, f"Output line {line_no} (case {case_idx}, indices): cannot parse"
        if len(toks) != k:
            return False, f"Case {case_idx}: expected {k} indices on line {line_no}, got {len(toks)}"

        idxs: List[int] = []
        for j, tok in enumerate(toks, start=1):
            v, err = _parse_strict_int(tok, f"Output line {line_no} (case {case_idx}, i_{j})")
            if err:
                return False, err
            if v is None:
                return False, f"Case {case_idx}: could not parse index i_{j}"
            idxs.append(v)

        # Validate indices constraints
        for j, v in enumerate(idxs, start=1):
            if v < 1 or v > n:
                return False, f"Case {case_idx}: index i_{j}={v} is out of range [1..n={n}]"

        # Must be strictly increasing
        for j in range(1, len(idxs)):
            if not (idxs[j - 1] < idxs[j]):
                return False, (
                    f"Case {case_idx}: indices must be strictly increasing, "
                    f"but i_{j}={idxs[j-1]} and i_{j+1}={idxs[j]}"
                )

        # Must keep first and last entries
        if idxs[0] != 1:
            return False, f"Case {case_idx}: first kept index must be 1, got {idxs[0]}"
        if idxs[-1] != n:
            return False, f"Case {case_idx}: last kept index must be n={n}, got {idxs[-1]}"

        # Check cost equality (required by statement; checkable without solving optimality)
        orig_cost = _cost_from_values(s)
        kept_vals = [s[i - 1] for i in idxs]
        kept_cost = _cost_from_values(kept_vals)
        if kept_cost != orig_cost:
            return False, (
                f"Case {case_idx}: shake cost mismatch: "
                f"Cost(original)={orig_cost}, Cost(kept)={kept_cost}"
            )

    return True, "OK"


if __name__ == "__main__":
    inp_path = os.environ.get("INPUT_PATH")
    out_path = os.environ.get("OUTPUT_PATH")
    if not inp_path or not out_path:
        raise SystemExit("Environment variables INPUT_PATH and OUTPUT_PATH must be set")
    with open(inp_path, "r", encoding="utf-8") as f:
        input_text = f.read()
    with open(out_path, "r", encoding="utf-8") as f:
        output_text = f.read()
    ok, _reason = check(input_text, output_text)
    print("True" if ok else "False")
