
import random

dist = [
    [0, 10, 15, 20, 25],
    [10, 0, 35, 25, 30],
    [15, 35, 0, 30, 20],
    [20, 25, 30, 0, 15],
    [25, 30, 20, 15, 0]
]

n = len(dist)
ants = 10
alpha = 1
beta = 2
evap = 0.5
q = 100

pher = [[1 for j in range(n)] for i in range(n)]

best = None
best_cost = float('inf')

for it in range(100):
    routes = []
    
    for a in range(ants):
        route = [0]
        unvisited = list(range(1, n))
        
        while unvisited:
            cur = route[-1]
            prob = []

            for city in unvisited:
                p = (pher[cur][city] ** alpha) * ((1 / dist[cur][city]) ** beta)
                prob.append(p)

            total = sum(prob)
            prob = [p / total for p in prob]

            nxt = random.choices(unvisited, weights=prob)[0]
            route.append(nxt)
            unvisited.remove(nxt)

        route.append(0)

        cost = sum(dist[route[i]][route[i+1]]
                   for i in range(n))

        routes.append((route, cost))

        if cost < best_cost:
            best_cost = cost
            best = route[:]

    for i in range(n):
        for j in range(n):
            pher[i][j] *= (1 - evap)

    for route, cost in routes:
        for i in range(n):
            x = route[i]
            y = route[i+1]
            pher[x][y] += q / cost
            pher[y][x] += q / cost

print("Best Delivery Route:")
print(" -> ".join(map(str, best)))
print("Minimum Distance:", best_cost)
