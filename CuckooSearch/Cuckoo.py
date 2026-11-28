
import random
import math

N = 10
Pa = 0.25
iterations = 10

def fitness(x):
    ac, light, fan = x

    energy = (35 - ac) * 0.8 + light * 0.2 + fan * 0.3

    temperature = ac - fan * 0.04
    brightness = 150 + light * 4

    penalty = 0

    if temperature < 22:
        penalty += (22 - temperature) * 100
    elif temperature > 26:
        penalty += (temperature - 26) * 100

    if brightness < 300:
        penalty += (300 - brightness) * 2

    return energy + penalty

def levy_flight():
    return random.gauss(0, 1) / (
        abs(random.gauss(0, 1)) ** (1 / 1.5) + 0.001
    )

def new_solution():
    return [
        random.uniform(22, 28),
        random.uniform(0, 100),
        random.uniform(0, 100)
    ]

def cuckoo_search():

    nests = [new_solution() for _ in range(N)]

    best = min(nests, key=fitness)

    for t in range(iterations):

        for i in range(N):

            new = nests[i].copy()

            step = levy_flight()

            for j in range(3):
                new[j] += step * random.random()

            new[0] = max(22, min(28, new[0]))
            new[1] = max(0, min(100, new[1]))
            new[2] = max(0, min(100, new[2]))

            k = random.randint(0, N - 1)

            if fitness(new) < fitness(nests[k]):
                nests[k] = new

        nests.sort(key=fitness)

        for i in range(int(Pa * N)):
            nests[N - 1 - i] = new_solution()

        current = min(nests, key=fitness)

        if fitness(current) < fitness(best):
            best = current.copy()

        print("Iteration", t + 1, "Fitness:", round(fitness(best), 2))

    return best

best = cuckoo_search()

print("\n--- SMART CLASSROOM MANAGEMENT ---")
print("Optimal AC Temperature:", round(best[0], 2), "C")
print("Optimal Light Intensity:", round(best[1], 2), "%")
print("Optimal Fan Speed:", round(best[2], 2), "%")
print("Minimum Energy Consumption:", round(fitness(best), 2))


OUTPUT:-
Iteration 1 Fitness: 27.18
Iteration 2 Fitness: 24.94
Iteration 3 Fitness: 21.89
Iteration 4 Fitness: 21.89
Iteration 5 Fitness: 21.89
Iteration 6 Fitness: 21.89
Iteration 7 Fitness: 21.85
Iteration 8 Fitness: 21.58
Iteration 9 Fitness: 21.58
Iteration 10 Fitness: 21.52

--- SMART CLASSROOM MANAGEMENT ---
Optimal AC Temperature: 25.73 C
Optimal Light Intensity: 68.7 %
Optimal Fan Speed: 1.2 %
Minimum Energy Consumption: 21.52
