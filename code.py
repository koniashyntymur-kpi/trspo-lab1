import random
import time
import math
import csv
import os

n_values = [
    1_000_000,
    10_000_000,
    100_000_000,
    1_000_000_000,
    10_000_000_000,
    100_000_000_000
]

os.makedirs("results", exist_ok=True)

file_name = "results/pi_monte_carlo_results.csv"

with open(file_name, "w", newline="") as f:
    writer = csv.writer(f)

    writer.writerow([
        "N",
        "pi_est",
        "accuracy",
        "execution_time",
        "time_per_point"
    ])

    for n in n_values:
        inside = 0

        start = time.time()

        for i in range(n):
            x = random.random()
            y = random.random()

            if x * x + y * y <= 1:
                inside += 1

        pi_est = 4 * inside / n

        end = time.time()

        exec_time = end - start
        accuracy = abs(pi_est - math.pi)
        time_per_point = exec_time / n

        print("N =", n)
        print("pi =", pi_est)
        print("accuracy =", accuracy)
        print("time =", exec_time)
        print("time_per_point =", time_per_point)
        print()

        writer.writerow([
            n,
            pi_est,
            accuracy,
            exec_time,
            time_per_point
        ])

print("done")
