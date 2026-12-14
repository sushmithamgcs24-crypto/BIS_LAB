
import random
import numpy as np

data = [
    [1000, 2, 200000],
    [1200, 2, 240000],
    [1500, 3, 300000],
    [1800, 3, 360000],
    [2000, 4, 400000],
    [2200, 4, 440000],
    [2500, 5, 500000]
]

def fitness(gene):
    err = 0

    for area, bed, price in data:
        pred = gene[0] * area + gene[1] * bed + gene[2]
        err += (pred - price) ** 2

    return err

pop = [[random.uniform(50, 200),
        random.uniform(1000, 10000),
        random.uniform(-50000, 50000)]
       for i in range(20)]

for it in range(100):
    pop.sort(key=fitness)

    new = pop[:5]

    while len(new) < 20:
        p = random.choice(pop[:5])
        child = p[:]

        j = random.randint(0, 2)
        child[j] += random.uniform(-1000, 1000)

        new.append(child)

    pop = new

best = min(pop, key=fitness)

area = float(input("Enter house area (sq.ft): "))
bed = int(input("Enter number of bedrooms: "))

price = best[0] * area + best[1] * bed + best[2]

print("Predicted House Price:", round(price, 2))
