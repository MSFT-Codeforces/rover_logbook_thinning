import sys


def compute_kept_indices(array_length: int, sensor_values: list) -> list:
    """
    Compute the lexicographically smallest minimum-size index subsequence
    that preserves the total shake cost and keeps indices 1 and n.

    Args:
        array_length: The length n of the sensor_values array.
        sensor_values: A list of integers representing sensor readings.

    Returns:
        A list of 1-based indices describing the required subsequence.
    """
    run_values = []
    run_starts = []

    position_index = 0
    while position_index < array_length:
        next_position = position_index + 1
        while (
            next_position < array_length
            and sensor_values[next_position] == sensor_values[position_index]
        ):
            next_position += 1

        run_values.append(sensor_values[position_index])
        run_starts.append(position_index + 1)
        position_index = next_position

    run_count = len(run_values)

    if run_count == 1:
        if array_length == 1:
            return [1]
        return [1, array_length]

    direction_signs = []
    run_index = 0
    while run_index < run_count - 1:
        if run_values[run_index + 1] > run_values[run_index]:
            direction_signs.append(1)
        else:
            direction_signs.append(-1)
        run_index += 1

    kept_run_indices = [0]
    internal_run_index = 1
    while internal_run_index <= run_count - 2:
        if (
            direction_signs[internal_run_index - 1]
            != direction_signs[internal_run_index]
        ):
            kept_run_indices.append(internal_run_index)
        internal_run_index += 1
    kept_run_indices.append(run_count - 1)

    kept_indices = []
    for kept_run_index in kept_run_indices:
        if kept_run_index == 0:
            kept_indices.append(1)
        elif kept_run_index == run_count - 1:
            kept_indices.append(array_length)
        else:
            kept_indices.append(run_starts[kept_run_index])

    return kept_indices


def main() -> None:
    """
    Read input, solve all test cases, and write outputs in the required format.

    Args:
        None

    Returns:
        None
    """
    input_tokens = sys.stdin.buffer.read().split()
    token_pointer = 0

    test_count = int(input_tokens[token_pointer])
    token_pointer += 1

    output_lines = []
    test_index = 0
    while test_index < test_count:
        array_length = int(input_tokens[token_pointer])
        token_pointer += 1

        sensor_values = []
        value_index = 0
        while value_index < array_length:
            sensor_values.append(int(input_tokens[token_pointer]))
            token_pointer += 1
            value_index += 1

        kept_indices = compute_kept_indices(array_length, sensor_values)
        output_lines.append(str(len(kept_indices)))
        output_lines.append(" ".join(map(str, kept_indices)))

        test_index += 1

    sys.stdout.write("\n".join(output_lines))


if __name__ == "__main__":
    main()