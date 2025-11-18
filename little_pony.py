m, n = map(int, input().split())

expectation = 0.0
for k in range(1, m + 1):
    prob = (k / m) ** n - ((k - 1) / m) ** n
    expectation += k * prob

print(f"{expectation:.12f}")
