import sys

sys.setrecursionlimit(200000)

n = int(input())
edges = [[] for _ in range(n)]

for _ in range(n - 1):
    u, v = map(int, input().split())
    edges[u - 1].append(v - 1)
    edges[v - 1].append(u - 1)


def dfs(v, parent):
    total = 0.0
    children = [to for to in edges[v] if to != parent]
    num_children = len(children)
    for child in children:
        child_expect = dfs(child, v)
        total += (1 + child_expect) / num_children
    return total


expectation = dfs(0, -1)
print(f"{expectation:.15f}")
