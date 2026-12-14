
import numpy as np

grid = np.zeros((6, 6), dtype=int)

grid[1, 2] = 1
grid[2, 2] = 1
grid[3, 4] = 1
grid[4, 1] = 1

start = (0, 0)
goal = (5, 5)

dist = np.full((6, 6), 999)
dist[goal] = 0

while True:
    new = dist.copy()

    for i in range(6):
        for j in range(6):
            if grid[i, j] == 1 or (i, j) == goal:
                continue

            vals = []

            for dx, dy in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                x, y = i + dx, j + dy

                if 0 <= x < 6 and 0 <= y < 6:
                    vals.append(dist[x, y] + 1)

            if vals:
                new[i, j] = min(vals)

    if np.array_equal(new, dist):
        break

    dist = new

path = [start]
cur = start

while cur != goal:
    i, j = cur
    nxt = None

    for dx, dy in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
        x, y = i + dx, j + dy

        if 0 <= x < 6 and 0 <= y < 6 and dist[x, y] < dist[i, j]:
            if grid[x, y] == 0:
                nxt = (x, y)
                break

    if nxt is None:
        print("No path found")
        break

    path.append(nxt)
    cur = nxt

if cur == goal:
    print("Robot Path:")
    print(path)
    print("Total Steps:", len(path) - 1)
