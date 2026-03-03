# Problem Idea: The Spectrum Hopping Path

## Inspiration
As a Systems and Telecommunications Engineer, I wanted to design a problem that reflects real-world network constraints, specifically frequency interference in fiber-optic links. The core idea was to take a classic shortest-path problem and add a "memory-dependent" constraint: you cannot use the same frequency twice in a row.

## Development Process
1.  **Initial Concept:** A simple graph where edges have colors. The rule was: "No two edges in a path can have the same color."
2.  **Refinement (The Twist):** I realized that "no same color in the whole path" is potentially NP-Hard or easily solvable with specific matchings. I refined it to "no same color **consecutively**."
3.  **Constraint Tuning:** To make it a Div1/Div2 problem, I set $N, M = 2 \cdot 10^5$. This forces an $O(M \log M)$ solution and disqualifies any $O(N^2)$ or $O(M^2)$ approaches.

## Why it challenges LLMs (like Qwen)
LLMs are excellent at recognizing "Shortest Path" patterns. 
-   **Qwen's Trap:** The model usually tries to expand the state to `(node, color)` using a dictionary per node. In a graph with $2 \cdot 10^5$ edges, this leads to a massive state explosion.
-   **The Failure Point:** Qwen implementations usually result in Time Limit Exceeded (TLE) or Memory Limit Exceeded (MLE) in Python because dictionary lookups and large queues are too slow for the 2.0s limit.
-   **The Human Insight:** A human expert knows that you only need to store the **two best distances** per node. This specific pruning technique is non-obvious for a model generating code without deep chain-of-thought reasoning.