"""Benchmark Merge Sort and 0/1 Knapsack on increasing input sizes."""
import random
import time
import matplotlib.pyplot as plt
from courier_planner import merge_sort, knapsack


def make_parcels(n):
    return [
        {"id": f"P{i}", "destination": f"D{i}", "weight": random.randint(1, 10),
         "deadline": f"{random.randint(8, 18):02d}:00",
         "priority": random.randint(1, 5), "value": random.randint(10, 100)}
        for i in range(n)
    ]


sizes = [10, 50, 100, 200, 400]
sort_times = []
knapsack_times = []

for n in sizes:
    data = make_parcels(n)

    start = time.perf_counter()
    merge_sort(data)
    sort_times.append(time.perf_counter() - start)

    start = time.perf_counter()
    knapsack(data, 50)
    knapsack_times.append(time.perf_counter() - start)

print("Size | Merge Sort (s) | Knapsack DP (s)")
for n, s, k in zip(sizes, sort_times, knapsack_times):
    print(f"{n:4} | {s:.8f} | {k:.8f}")

plt.figure()
plt.plot(sizes, sort_times, marker="o", label="Merge Sort")
plt.plot(sizes, knapsack_times, marker="o", label="0/1 Knapsack DP")
plt.xlabel("Number of parcels")
plt.ylabel("Runtime (seconds)")
plt.title("Courier Planner - Runtime Comparison")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("charts/runtime_comparison.png", dpi=160)
print("\\nChart saved to charts/runtime_comparison.png")
