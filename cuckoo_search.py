import math
import random


def fitness(x):
    return x * (10 - x)


def levy_step(beta=1.5):
    num = math.gamma(1 + beta) * math.sin(math.pi * beta / 2)
    den = math.gamma((1 + beta) / 2) * beta * (2 ** ((beta - 1) / 2))
    sigma_u = (num / den) ** (1 / beta)
    u = random.gauss(0, sigma_u)
    v = max(abs(random.gauss(0, 1)), 1e-12)
    return u / (v ** (1 / beta))


n = 20
iterations = 50
pa = 0.25
alpha = 0.1

nests = [random.uniform(0, 10) for _ in range(n)]
best = max(nests, key=fitness)

for _ in range(iterations):
    for i in range(n):
        candidate = nests[i] + alpha * levy_step()
        candidate = max(0, min(10, candidate))
        j = random.randrange(n)
        if fitness(candidate) > fitness(nests[j]):
            nests[j] = candidate

    nests.sort(key=fitness)
    abandon_count = int(pa * n)
    for i in range(abandon_count):
        k1, k2 = random.sample(range(n), 2)
        new_nest = nests[i] + random.random() * (nests[k1] - nests[k2])
        nests[i] = max(0, min(10, new_nest))

    current_best = max(nests, key=fitness)
    if fitness(current_best) > fitness(best):
        best = current_best

print("Best Solution:", best)
print("Maximum Fitness:", fitness(best))
