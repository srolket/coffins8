n, p = map(int, input().split())
probs = []

for _ in range(n):
    l, r = map(int, input().split())
    total = r - l + 1
    count = r // p - (l - 1) // p
    probs.append(count / total)

result = 0.0
for i in range(n):
    j = (i + 1) % n
    P = 1 - (1 - probs[i]) * (1 - probs[j])
    result += 2000 * P

print(result)
