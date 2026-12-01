"""
COURIER PLANNING AND OPTIMIZATION SYSTEM
Algorithms: Merge Sort, 0/1 Knapsack DP, Dijkstra, Nearest-Neighbour TSP
Run: python courier_planner.py
"""

import json
import time
from pathlib import Path
import heapq

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "parcels.json"


def merge_sort(parcels):
    """Sort by priority (high first), then deadline (early first)."""
    if len(parcels) <= 1:
        return parcels[:]

    mid = len(parcels) // 2
    left = merge_sort(parcels[:mid])
    right = merge_sort(parcels[mid:])
    result = []
    i = j = 0

    def key(p):
        return (-p["priority"], p["deadline"])

    while i < len(left) and j < len(right):
        if key(left[i]) <= key(right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    return result + left[i:] + right[j:]


def knapsack(parcels, capacity):
    """0/1 Knapsack: maximize total value without exceeding capacity."""
    n = len(parcels)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        weight = parcels[i - 1]["weight"]
        value = parcels[i - 1]["value"]
        for cap in range(capacity + 1):
            dp[i][cap] = dp[i - 1][cap]
            if weight <= cap:
                dp[i][cap] = max(
                    dp[i][cap],
                    value + dp[i - 1][cap - weight]
                )

    selected = []
    cap = capacity
    for i in range(n, 0, -1):
        if dp[i][cap] != dp[i - 1][cap]:
            selected.append(parcels[i - 1])
            cap -= parcels[i - 1]["weight"]

    selected.reverse()
    return selected, dp[n][capacity], dp


def dijkstra(graph, start):
    """Return shortest distances and parent pointers from start."""
    distances = {node: float("inf") for node in graph}
    parents = {node: None for node in graph}
    distances[start] = 0
    pq = [(0, start)]

    while pq:
        current_distance, node = heapq.heappop(pq)
        if current_distance != distances[node]:
            continue

        for neighbour, weight in graph[node].items():
            new_distance = current_distance + weight
            if new_distance < distances[neighbour]:
                distances[neighbour] = new_distance
                parents[neighbour] = node
                heapq.heappush(pq, (new_distance, neighbour))

    return distances, parents


def reconstruct_path(parents, start, end):
    path = []
    node = end
    while node is not None:
        path.append(node)
        if node == start:
            break
        node = parents[node]
    path.reverse()
    return path if path and path[0] == start else []


def nearest_neighbour_route(graph, start, destinations):
    """Approximate TSP route using Dijkstra distances between stops."""
    remaining = set(destinations)
    current = start
    route = [start]
    total_distance = 0
    legs = []

    while remaining:
        distances, parents = dijkstra(graph, current)
        reachable = [(distances[d], d) for d in remaining]
        distance, next_stop = min(reachable)

        if distance == float("inf"):
            raise ValueError(f"No path from {current} to any remaining destination.")

        path = reconstruct_path(parents, current, next_stop)
        legs.append((current, next_stop, distance, path))
        total_distance += distance
        route.append(next_stop)
        remaining.remove(next_stop)
        current = next_stop

    return route, total_distance, legs


def load_data():
    with DATA_FILE.open("r", encoding="utf-8") as file:
        return json.load(file)


def main():
    data = load_data()
    parcels = data["parcels"]
    graph = data["graph"]
    start = data["depot"]
    capacity = data["vehicle_capacity"]

    print("=" * 65)
    print("       COURIER PLANNING AND OPTIMIZATION SYSTEM")
    print("=" * 65)

    t0 = time.perf_counter()
    sorted_parcels = merge_sort(parcels)
    sort_time = time.perf_counter() - t0

    print("\n1) PARCEL PRIORITIZATION (MERGE SORT)")
    for p in sorted_parcels:
        print(f'{p["id"]}: {p["destination"]:<12} Priority={p["priority"]} '
              f'Deadline={p["deadline"]}')

    t0 = time.perf_counter()
    selected, total_value, dp = knapsack(sorted_parcels, capacity)
    pack_time = time.perf_counter() - t0

    print(f"\n2) OPTIMAL PACKING (0/1 KNAPSACK)")
    print(f"Vehicle capacity: {capacity} kg")
    print("Selected parcels:")
    for p in selected:
        print(f'  {p["id"]} -> {p["destination"]} | '
              f'{p["weight"]} kg | value {p["value"]}')
    print(f"Total weight: {sum(p['weight'] for p in selected)} kg")
    print(f"Total selected value: {total_value}")

    destinations = list(dict.fromkeys(p["destination"] for p in selected))
    t0 = time.perf_counter()
    route, route_distance, legs = nearest_neighbour_route(graph, start, destinations)
    route_time = time.perf_counter() - t0

    print("\n3) DELIVERY ROUTE (DIJKSTRA + NEAREST NEIGHBOUR)")
    print("Visit order: " + " -> ".join(route))
    print(f"Total route distance: {route_distance} km")
    print("Shortest path for each leg:")
    for a, b, distance, path in legs:
        print(f"  {a} -> {b}: {' -> '.join(path)} ({distance} km)")

    print("\n4) ALGORITHM RUNTIME")
    print(f"Merge Sort:       {sort_time:.8f} seconds")
    print(f"Knapsack DP:      {pack_time:.8f} seconds")
    print(f"Route planning:   {route_time:.8f} seconds")

    print("\n5) SUMMARY")
    print(f"Parcels received: {len(parcels)}")
    print(f"Parcels selected: {len(selected)}")
    print(f"Vehicle load: {sum(p['weight'] for p in selected)}/{capacity} kg")
    print(f"Delivery stops: {len(destinations)}")
    print(f"Estimated route: {route_distance} km")
    print("=" * 65)


if __name__ == "__main__":
    main()
