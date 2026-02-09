
def can_jump(s, i, j):
    """Check if we can jump from index i to index j."""
    if i + 1 == j:
        return True  # Adjacent indices, always can jump
    
    min_val = min(s[i], s[j])
    max_val = max(s[i], s[j])
    
    for k in range(i + 1, j):
        if s[k] < min_val or s[k] > max_val:
            return False
    return True

def solve(n, s):
    if n == 1:
        return 1, [1]
    
    # dp_from[i] = minimum number of indices needed to go from i to n-1 (inclusive)
    dp_from = [float('inf')] * n
    dp_from[n - 1] = 1
    
    # Compute dp_from for all indices
    for i in range(n - 2, -1, -1):
        for j in range(i + 1, n):
            if can_jump(s, i, j):
                dp_from[i] = min(dp_from[i], dp_from[j] + 1)
    
    # Reconstruct lexicographically smallest path
    path = [0]
    i = 0
    
    while i < n - 1:
        # Find the smallest next index j such that dp_from[j] == dp_from[i] - 1
        for j in range(i + 1, n):
            if can_jump(s, i, j) and dp_from[j] == dp_from[i] - 1:
                path.append(j)
                i = j
                break
    
    k = len(path)
    path_1indexed = [x + 1 for x in path]  # Convert to 1-indexed
    return k, path_1indexed

# Read input
t = int(input())
for _ in range(t):
    n = int(input())
    s = list(map(int, input().split()))
    k, path = solve(n, s)
    print(k)
    print(' '.join(map(str, path)))
