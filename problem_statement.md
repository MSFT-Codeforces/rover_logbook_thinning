**Rover Logbook Thinning**

Time Limit: **1 seconds**

Memory Limit: **128 MB**

A Mars rover recorded a log of sensor readings while driving in a straight line. The log is an integer array $s=[s_1,s_2,\dots,s_n]$.

The **shake cost** of a log is defined as:
$$
\text{Cost}(s)=\sum_{i=1}^{n-1} |s_i-s_{i+1}|
$$
(For $n=1$, the cost is $0$.)

Due to limited storage, you must **thin** the log by keeping only some entries, under these rules:

- You must keep the **first** and **last** entries.
- The resulting log must be a **subsequence** of the original log.
- The shake cost must remain **exactly the same**.

Formally, choose indices
$$
1=i_1<i_2<\cdots<i_k=n
$$
and form $b=[s_{i_1},s_{i_2},\dots,s_{i_k}]$ such that $\text{Cost}(b)=\text{Cost}(s)$.

Among all valid choices:
1. Minimize $k$ (keep as few entries as possible).
2. If multiple answers have the same minimum $k$, output the **lexicographically smallest** index sequence $(i_1,\dots,i_k)$.

Lexicographic order: at the first position where two sequences differ, the one with the smaller index is smaller.

**Input Format:-**

The first line contains an integer $t$ $(1 \le t \le 10^4)$ — the number of test cases.

For each test case:
- The first line contains an integer $n$ $(1 \le n \le 3 \cdot 10^5)$.
- The second line contains $n$ integers $s_1,s_2,\dots,s_n$ $(0 \le s_i \le 10^9)$.

**Output Format:-**

For each test case:
- Print an integer $k$ — the number of kept indices.
- Print $k$ integers $i_1,i_2,\dots,i_k$ — the kept indices.

**Constraints:-**

- $1 \le t \le 10^4$
- $1 \le n \le 3 \cdot 10^5$
- $0 \le s_i \le 10^9$
- The sum of $n$ over all test cases does not exceed $3 \cdot 10^5$.
**Examples:-**
 - **Input:**
```
1
10
0 1000000000 1000000000 0 0 1000000000 1000000000 0 0 1000000000
```

 - **Output:**
```
6
1 2 4 6 8 10
```

 - **Input:**
```
4
1
2
2
1 3
4
5 5 5 5
6
2 2 9 1 1 7
```

 - **Output:**
```
1
1
2
1 2
2
1 4
4
1 3 4 6
```

**Note:-**
- In the first example, the log has many consecutive equal values (for example, $s_2=s_3=10^9$ and $s_4=s_5=0$). Keeping indices $(1,2,4,6,8,10)$ gives the subsequence $[0,10^9,0,10^9,0,10^9]$, whose cost is
  $$
  |0-10^9|+|10^9-0|+|0-10^9|+|10^9-0|+|0-10^9|=5\cdot 10^9,
  $$
  equal to the original cost; the removed indices only contributed $0$-jumps inside flat segments.

- In the first example, for the second sample input (test case 1 with $n=1$), the cost is $0$ by definition, and the only valid subsequence that keeps both the first and last element is to keep index $(1)$.

- In the first example, for the second sample input (test case 2 with $n=2$ and $[1,3]$), both endpoints must be kept, so the only possible index sequence is $(1,2)$, and the cost stays $|1-3|$.

- In the first example, for the second sample input (test case 3 with $[5,5,5,5]$), the original cost is $0$, so keeping only the forced endpoints $(1,4)$ preserves the cost: $\text{Cost}([5,5])=0$.

- In the first example, for the second sample input (test case 4 with $[2,2,9,1,1,7]$), removing the repeated values at indices $2$ and $5$ does not change the cost because
  $$
  |2-2|+|2-9|=|2-9| \quad\text{and}\quad |1-1|+|1-7|=|1-7|.
  $$
  Keeping indices $(1,3,4,6)$ yields values $[2,9,1,7]$ with cost $|2-9|+|9-1|+|1-7|$, matching the original. Among choices of the same minimum size, index $4$ is chosen over $5$ (both have value $1$) to make the index sequence lexicographically smallest.