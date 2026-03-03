# Solution Explanation - The Spectrum Hopping Path

## Algorithm Overview
The problem is solved using a **Modified Dijkstra's Algorithm**. A standard Dijkstra approach tracks the shortest distance to each node $u$. However, because of the constraint that no two consecutive edges can have the same color $c$ (frequency), the "state" in our graph must be defined by both the current node and the color of the edge used to reach it.

## State Optimization
A naive approach would store a distance for every possible `(node, incoming_color)` pair. In a worst-case scenario where each edge has a unique color, this could lead to a massive number of states, making the memory and time complexity $O(M^2)$, which is inefficient in Python for $N, M = 2 \cdot 10^5$.

To optimize, we observe that for any node $u$, we only need to keep track of the **two best distances**:
1.  **$d_1$**: The absolute minimum distance to reach node $u$ with any color $c_1$.
2.  **$d_2$**: The minimum distance to reach node $u$ with a color $c_2$ such that $c_2 \neq c_1$.

Any other path reaching node $u$ with a distance $d_3 > d_2$ is redundant, as it won't offer a better continuation than either the absolute best path or the best path with an alternative color.

## Complexity
- **Time Complexity:** $O(M \log M)$ due to the priority queue operations, where each edge is relaxed at most twice.
- **Space Complexity:** $O(N + M)$ to store the adjacency list and the two best distances per node.