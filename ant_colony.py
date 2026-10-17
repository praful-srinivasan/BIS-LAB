from math import dist
from random import Random

rng = Random(7)
cities = [(0, 0), (1, 5), (5, 2), (6, 6), (8, 3)]
n = len(cities)
distance = [[dist(a, b) for b in cities] for a in cities]
trail = [[1.0] * n for _ in cities]
best_route, best_length = [], float("inf")

for _ in range(50):
    tours = []
    for _ in range(10):
        route = [rng.randrange(n)]
        remaining = [i for i in range(n) if i != route[0]]
        while remaining:
            i = route[-1]
            weights = [trail[i][j] / distance[i][j]**2
                       for j in remaining]
            j = rng.choices(remaining, weights=weights)[0]
            route.append(j)
            remaining.remove(j)
        route.append(route[0])
        length = sum(distance[i][j] for i, j in zip(route, route[1:]))
        tours.append((route, length))
        if length < best_length:
            best_route, best_length = route, length

    for row in trail:
        for j in range(n):
            row[j] *= 0.5
    for route, length in tours:
        for i, j in zip(route, route[1:]):
            trail[i][j] += 100 / length
            trail[j][i] += 100 / length

print("Best route:", [chr(65 + i) for i in best_route[:-1]])
print("Shortest distance:", best_length)