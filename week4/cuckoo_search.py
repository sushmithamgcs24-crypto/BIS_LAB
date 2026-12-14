
import random

def fitness(x):
    return (x - 75) ** 2 + 100

n = 10
pa = 0.25
nests = [random.uniform(50, 100) for i in range(n)]

best = min(nests, key=fitness)

for it in range(100):
    for i in range(n):
        step = random.uniform(-5, 5)
        new = nests[i] + step
        new = max(50, min(100, new))

        j = random.randint(0, n - 1)

        if fitness(new) < fitness(nests[j]):
            nests[j] = new

    for i in range(n):
        if random.random() < pa:
            nests[i] = random.uniform(50, 100)

    cur = min(nests, key=fitness)

    if fitness(cur) < fitness(best):
        best = cur

print("Optimal Furnace Temperature:", round(best, 2), "°C")
print("Minimum Energy Cost:", round(fitness(best), 2))
