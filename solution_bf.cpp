#include <iostream>
#include <vector>
#include <algorithm>
#include <cstdlib>

using namespace std;

static bool isLexSmaller(const vector<int>& a, const vector<int>& b) {
    // Standard lexicographic compare.
    size_t m = min(a.size(), b.size());
    for (size_t i = 0; i < m; i++) {
        if (a[i] != b[i]) {
            return a[i] < b[i];
        }
    }
    return a.size() < b.size();
}

static long long computeCostByIndices(const vector<long long>& s, const vector<int>& indices) {
    long long cost = 0;
    for (size_t j = 0; j + 1 < indices.size(); j++) {
        int i1 = indices[j] - 1;       // convert to 0-based
        int i2 = indices[j + 1] - 1;   // convert to 0-based
        cost += llabs(s[i1] - s[i2]);
    }
    return cost;
}

static vector<int> buildKeptIndices(int n, const vector<int>& chosenInterior) {
    vector<int> indices;
    indices.reserve(chosenInterior.size() + 2);
    indices.push_back(1);
    for (int idx : chosenInterior) {
        indices.push_back(idx);
    }
    indices.push_back(n);
    return indices;
}

/*
    Exhaustive enumeration of all subsequences that keep indices 1 and n.
    This is intentionally exponential in (n-2) and meant only as a brute-force baseline.

    Implemented iteratively (explicit stack) to avoid recursion depth issues.
*/
static vector<int> bruteForceBest(const vector<long long>& s) {
    int n = (int)s.size();

    long long originalCost = 0;
    for (int i = 0; i + 1 < n; i++) {
        originalCost += llabs(s[i] - s[i + 1]);
    }

    // Initialize with keeping all indices (always valid).
    vector<int> bestIndices;
    bestIndices.reserve(n);
    for (int i = 1; i <= n; i++) {
        bestIndices.push_back(i);
    }

    vector<int> chosenInterior;

    // Enumerate all subsets of interior indices {2,3,...,n-1}.
    // State machine per position:
    // stage 0 -> explore "exclude pos"
    // stage 1 -> explore "include pos"
    // stage 2 -> done, backtrack (and undo include if it happened)
    struct Frame {
        int pos;
        int stage;
    };

    vector<Frame> stack;
    stack.reserve(max(1, n));
    stack.push_back({2, 0}); // start decision at index 2

    while (!stack.empty()) {
        Frame &f = stack.back();

        if (f.pos == n) {
            vector<int> indices = buildKeptIndices(n, chosenInterior);
            long long cost = computeCostByIndices(s, indices);

            if (cost == originalCost) {
                if (indices.size() < bestIndices.size()) {
                    bestIndices = indices;
                } else if (indices.size() == bestIndices.size() && isLexSmaller(indices, bestIndices)) {
                    bestIndices = indices;
                }
            }

            stack.pop_back();
            continue;
        }

        if (f.stage == 0) {
            // Exclude f.pos
            f.stage = 1;
            stack.push_back({f.pos + 1, 0});
        } else if (f.stage == 1) {
            // Include f.pos
            f.stage = 2;
            chosenInterior.push_back(f.pos);
            stack.push_back({f.pos + 1, 0});
        } else {
            // Done with both branches; if we included at stage==1, undo it here.
            if (!chosenInterior.empty() && chosenInterior.back() == f.pos) {
                chosenInterior.pop_back();
            }
            stack.pop_back();
        }
    }

    return bestIndices;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int t;
    cin >> t;
    while (t--) {
        int n;
        cin >> n;
        vector<long long> s(n);
        for (int i = 0; i < n; i++) {
            cin >> s[i];
        }

        if (n == 1) {
            cout << 1 << "\n";
            cout << 1 << "\n";
            continue;
        }

        vector<int> answer = bruteForceBest(s);

        cout << (int)answer.size() << "\n";
        for (int i = 0; i < (int)answer.size(); i++) {
            if (i) cout << ' ';
            cout << answer[i];
        }
        cout << "\n";
    }

    return 0;
}