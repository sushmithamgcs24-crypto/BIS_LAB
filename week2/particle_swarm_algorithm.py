
import random
import math

users = [(2, 3), (5, 4), (8, 7), (3, 8), (7, 2),
         (9, 5), (4, 6), (6, 9)]

n = 20
w = 0.5
c1 = 1.5
c2 = 1.5

pos = [[random.uniform(0, 10), random.uniform(0, 10)]
       for i in range(n)]

vel = [[0, 0] for i in range(n)]

pbest = [p[:] for p in pos]

def fitness(x, y):
    cov = 0

    for ux, uy in users:
        d = math.sqrt((x - ux)**2 + (y - uy)**2)

        if d <= 5:
            cov += 1

    return cov

gbest = max(pbest, key=lambda p: fitness(p[0], p[1]))[:]

for it in range(100):
    for i in range(n):
        for j in range(2):
            r1 = random.random()
            r2 = random.random()

            vel[i][j] = (w * vel[i][j] +
                         c1 * r1 * (pbest[i][j] - pos[i][j]) +
                         c2 * r2 * (gbest[j] - pos[i][j]))

            pos[i][j] += vel[i][j]
            pos[i][j] = max(0, min(10, pos[i][j]))

        if fitness(pos[i][0], pos[i][1]) > fitness(pbest[i][0], pbest[i][1]):
            pbest[i] = pos[i][:]

        if fitness(pos[i][0], pos[i][1]) > fitness(gbest[0], gbest[1]):
            gbest = pos[i][:]

print("Optimal Tower Location:")
print("X coordinate:", round(gbest[0], 2))
print("Y coordinate:", round(gbest[1], 2))
print("Maximum Coverage:", fitness(gbest[0], gbest[1]), "users")
