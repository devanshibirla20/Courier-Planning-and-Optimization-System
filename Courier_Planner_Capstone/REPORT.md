# DAA Capstone Report: Courier Planning and Optimization System

## 1. Problem Statement
A courier service receives parcels for multiple destinations. A vehicle has limited carrying capacity. The system must prioritize parcels, choose a valuable feasible subset, and plan a short delivery route.

## 2. Objectives
- Sort parcels by priority and delivery deadline.
- Select parcels without exceeding vehicle capacity.
- Represent delivery points and roads as a weighted graph.
- Find shortest paths and create an approximate delivery sequence.
- Measure runtime on different input sizes.

## 3. Data Design
Each parcel contains: parcel ID, destination, weight (kg), deadline, priority (1–5), and value. The road network is represented using an adjacency list where each edge stores a non-negative distance in kilometres.

## 4. Algorithms and Rationale
### Merge Sort
Merge Sort recursively divides the parcel list, sorts each half, and merges them. The comparison key is higher priority first, followed by earlier deadline. Its time complexity is O(n log n).

### 0/1 Knapsack using Dynamic Programming
Let dp[i][c] be the maximum value obtainable using the first i parcels with capacity c. For each parcel, either exclude it or include it if its weight fits:
`dp[i][c] = max(dp[i-1][c], value[i] + dp[i-1][c-weight[i]])`.
The final answer is dp[n][W]. Time and space complexity are O(nW).

### Dijkstra's Algorithm
Dijkstra uses a min-priority queue to repeatedly process the currently closest vertex and relax its outgoing edges. It finds shortest paths when all edge weights are non-negative. With a binary heap, complexity is O((V+E) log V).

### Nearest Neighbour TSP Approximation
Starting at the warehouse, repeatedly choose the unvisited destination with the smallest shortest-path distance from the current location. This is a heuristic; it is fast and simple but does not guarantee the optimal TSP route.

## 5. Integration
The application first sorts all parcels, then applies Knapsack to choose the feasible parcel subset. It extracts the selected destinations, uses Dijkstra to calculate shortest paths between the current point and unvisited destinations, and applies Nearest Neighbour to create the visit order.

## 6. Testing
The sample dataset contains six parcels and six delivery points connected to a warehouse. Run `python courier_planner.py` to see the selected parcels, packing weight, route, route distance, and measured runtimes. Run `python benchmark.py` to test increasing parcel counts and generate a runtime chart.

## 7. Limitations and Future Scope
- Nearest Neighbour may not produce the globally optimal route.
- The prototype assumes static road distances and non-negative edge weights.
- It uses one vehicle and integer parcel weights.
- Future improvements include traffic-aware weights, delivery time windows, multiple vehicles, and a graphical interface.

## 8. Conclusion
The project demonstrates how sorting, dynamic programming, graph shortest paths, approximation techniques, and runtime analysis can be integrated into a single courier-planning prototype.
