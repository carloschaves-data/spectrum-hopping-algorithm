import sys
import heapq

def solve():
    # 1. Ultra-fast Input Reading
    input_data = sys.stdin.buffer.read()
    if not input_data:
        return
    
    # Create an iterator over the bytes, converting to int on the fly
    # This avoids creating a massive list of strings from split()
    iterator = map(int, input_data.split())
    
    try:
        N = next(iterator)
        M = next(iterator)
    except StopIteration:
        return

    # 2. Graph Construction
    # Using a list of lists. Each element is a tuple (v, w, c)
    adj = [[] for _ in range(N + 1)]
    
    # Pre-fill adjacency list
    # We consume the iterator directly in a loop for speed
    for _ in range(M):
        u = next(iterator)
        v = next(iterator)
        w = next(iterator)
        c = next(iterator)
        adj[u].append((v, w, c))
        adj[v].append((u, w, c))

    # 3. Initialization
    INF = 10**18  # Larger than any possible path sum (2e5 * 1e9)
    
    # Arrays for state tracking
    # min1[i]: Best distance to i
    # col1[i]: Color of the last edge for min1[i]
    # min2[i]: Best distance to i with a last edge color != col1[i]
    min1 = [INF] * (N + 1)
    col1 = [0] * (N + 1)
    min2 = [INF] * (N + 1)

    # Priority Queue: (distance, u, last_color)
    pq = []
    
    # Start at node 1
    min1[1] = 0
    col1[1] = 0
    heapq.heappush(pq, (0, 1, 0))
    
    # Localize frequently used methods to avoid attribute lookup overhead
    heappush = heapq.heappush
    heappop = heapq.heappop
    
    while pq:
        d, u, last_c = heappop(pq)
        
        # Strict Pruning
        # If the popped state is worse than the best known for its specific color context, skip.
        if last_c == col1[u]:
            if d > min1[u]:
                continue
        else:
            if d > min2[u]:
                continue
        
        # Iterate neighbors
        for v, w, c in adj[u]:
            # Constraint: Consecutive edges cannot have same color
            if c == last_c:
                continue
            
            new_dist = d + w
            
            # Update Logic for Node v
            # We need to determine if this new path improves min1 or min2
            
            current_best = min1[v]
            current_best_col = col1[v]
            current_second = min2[v]
            
            updated = False
            
            if new_dist < current_best:
                if c != current_best_col:
                    # New best is different color: shift old best to second
                    min2[v] = current_best
                    min1[v] = new_dist
                    col1[v] = c
                    updated = True
                else:
                    # New best is same color: just update value
                    min1[v] = new_dist
                    updated = True
            elif new_dist < current_second and c != current_best_col:
                # Improves second best and has different color from best
                min2[v] = new_dist
                updated = True
            
            if updated:
                heappush(pq, (new_dist, v, c))

    result = min1[N]
    if result >= INF:
        print("-1")
    else:
        print(result)

if __name__ == '__main__':
    solve()