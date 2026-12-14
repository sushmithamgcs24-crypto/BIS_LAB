
import random

dist = [
    [0, 10, 15, 20, 25],
    [10, 0, 35, 25, 30],
    [15, 35, 0, 30, 20],
    [20, 25, 30, 0, 15],
    [25, 30, 20, 15, 0]
]

n = len(dist)
wolves = 10
pos = [random.sample(range(1, n), n-1) for i in range(wolves)]

def fitness(route):
    r = [0] + route + [0]
    return sum(dist[r[i]][r[i+1]] for i in range(n))

best = None
best_cost = float('inf')

for it in range(100):
    scores = [(fitness(p), p) for p in pos]
    scores.sort(key=lambda x: x[0])

    alpha = scores[0][1]
    beta = scores[1][1]
    delta = scores[2][1]

    if scores[0][0] < best_cost:
        best_cost = scores[0][0]
        best = alpha[:]

    a = 2 - 2 * it / 100

    new_pos = []

    for p in pos:
        new = []

        for j in range(n-1):
            x1 = alpha[j] if random.random() < 0.5 else beta[j]
            x2 = beta[j] if random.random() < 0.5 else delta[j]
            x3 = delta[j] if random.random() < 0.5 else alpha[j]

            val = random.choice([x1, x2, x3])
            new.append(val)

        new = sorted(set(new) | set(range(1, n)))
        new = new[:n-1]

        if len(new) < n-1:
            new += [x for x in range(1, n) if x not in new]

        new_pos.append(new)

    pos = new_pos

print("Best Delivery Route:")
print(" -> ".join(map(str, [0] + best + [0])))
print("Minimum Transportation Cost:", best_cost)
