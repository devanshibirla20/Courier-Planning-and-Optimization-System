# Courier Planning and Optimization System

## Overview
A Python prototype that prioritizes parcels, chooses the best set of parcels within vehicle capacity, and creates an approximate delivery route.

## Algorithms
1. **Merge Sort** – orders parcels by priority (descending), then deadline (ascending).
2. **0/1 Knapsack using Dynamic Programming** – maximizes the sum of parcel values without exceeding vehicle capacity.
3. **Dijkstra's Algorithm** – computes shortest paths on a weighted graph. All edge weights must be non-negative.
4. **Nearest Neighbour TSP Approximation** – repeatedly visits the closest unvisited destination using Dijkstra distances.

## Requirements
- Python 3.9+
- matplotlib (only needed for benchmark chart)

## Run the main application
Open a terminal in this folder and run:
```bash
python courier_planner.py
```

## Run performance testing
Install matplotlib if needed:
```bash
python -m pip install matplotlib
```
Then run:
```bash
python benchmark.py
```
The chart is saved to `charts/runtime_comparison.png`.

## Input data
Edit `data/parcels.json`.
- `depot`: starting location
- `vehicle_capacity`: maximum parcel weight
- `parcels`: each parcel's id, destination, weight, deadline, priority and value
- `graph`: weighted adjacency-list representation of roads (distance in km)

The graph is undirected in the sample, so each road is listed in both directions.

## Complexity
| Component | Time complexity | Space complexity |
|---|---:|---:|
| Merge Sort | O(n log n) | O(n) |
| 0/1 Knapsack DP | O(nW) | O(nW) |
| Dijkstra (binary heap) | O((V+E) log V) | O(V+E) |
| Nearest Neighbour TSP | O(k * (V+E) log V) for this implementation | O(V+E+k) |

Here n = number of parcels, W = integer vehicle capacity, V = graph vertices, E = graph edges, k = selected delivery stops.

## Important assumptions
- Parcel weights and vehicle capacity are positive integers (kg).
- Road distances are non-negative.
- The value field represents business value/benefit; Knapsack maximizes total value, not priority.
- The route is an approximation, not guaranteed to be the globally shortest TSP tour.
- This is a prototype: it does not model traffic, time windows during travel, or multiple vehicles.
