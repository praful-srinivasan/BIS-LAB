import random

n = 10
iterations = 50
dim = 1
lb = -10
ub = 10


def fitness(x):
    return sum(v**2 for v in x)


def step_toward(leader, wolf, a):
    updated = []
    for l_val, w_val in zip(leader, wolf):
        A = 2 * a * random.random() - a
        C = 2 * random.random()
        D = abs(C * l_val - w_val)
        updated.append(l_val - A * D)
    return updated


wolves = [[random.uniform(lb, ub) for _ in range(dim)] for _ in range(n)]

for t in range(iterations):
    wolves.sort(key=fitness)
    alpha, beta, delta = wolves[0][:], wolves[1][:], wolves[2][:]
    a = 2 - 2 * t / iterations
    for i in range(n):
        x1 = step_toward(alpha, wolves[i], a)
        x2 = step_toward(beta, wolves[i], a)
        x3 = step_toward(delta, wolves[i], a)
        wolves[i] = [
            max(lb, min(ub, (v1 + v2 + v3) / 3))
            for v1, v2, v3 in zip(x1, x2, x3)
        ]

best = min(wolves, key=fitness)
print("Best Solution:", best)
print("Minimum Fitness:", fitness(best))
