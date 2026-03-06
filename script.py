delta = [
    [1,  0],  # state 0
    [1,  2],  # state 1
    [3,  0],  # state 2
    [4,  2],  # state 3
    [1,  5],  # state 4
    [6,  0],  # state 5
    [4,  7],  # state 6
    [3,  8],  # state 7
    [9,  0],  # state 8
    [1,  2],  # state 9
]

P = "abaababba"
T = "aabaabaababbaabaabaa"

m = len(P)
n = len(T)

q = 0
for i in range(1, n + 1):
    c = T[i - 1]
    col = 0 if c == 'a' else 1

    q = delta[q][col]
    print(f"i={i:2}  T[i]={c}  state={q}")

    if q == m:
        print(f"--> Match found at shift {i - m}  (T[{i - m + 1}..{i}])")
