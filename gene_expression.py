from operator import add, sub, mul
from random import Random

rng = Random(7)
ops = {"+": add, "-": sub, "*": mul}
terminals = [1, 2, 3, 4, 5]
head = list(ops) + terminals
pools = [head] * 4 + [terminals] * 5

def express(gene):
    children = {}
    next_child = 1
    # Read the coding region in level order.
    for i, symbol in enumerate(gene):
        if i >= next_child:
            break
        if symbol in ops:
            children[i] = (next_child, next_child + 1)
            next_child += 2

    values = list(gene[:next_child])
    for i in reversed(children):
        left, right = children[i]
        values[i] = ops[gene[i]](values[left], values[right])
    return max(0, min(10, values[0]))

def fitness(gene):
    x = express(gene)
    return x * (10 - x)

population = [[rng.choice(pool) for pool in pools] for _ in range(20)]
for _ in range(50):
    children = [max(population, key=fitness)]
    while len(children) < len(population):
        a, b = [max(rng.sample(population, 3), key=fitness)
                for _ in range(2)]
        cut = rng.randrange(1, len(pools))
        child = a[:cut] + b[cut:]
        child = [rng.choice(pool) if rng.random() < 0.2 else symbol
                 for symbol, pool in zip(child, pools)]
        children.append(child)
    population = children

best = max(population, key=fitness)
print("Best solution:", express(best))
print("Maximum fitness:", fitness(best))
