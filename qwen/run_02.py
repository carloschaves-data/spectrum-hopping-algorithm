import sys
import heapq

# Increase recursion depth just in case, though the solution is iterative.
sys.setrecursionlimit(200005)

def solve():
    # Use fast I/O for large inputs
    input_data = sys.stdin.read
    data = input_data().split()
    
    if not data:
        return

    iterator = iter(data)
    
    try:
        N = int(next(iterator))
        M = int(next(iterator))
    except StopIteration:
        return

    # Adjacency list: adj[u] contains tuples (v, w, c)
    adj = [[] for _ in range(N + 1)]
    
    for _ in range(M):
        u = int(next(iterator))
        v = int(next(iterator))
        w = int(next(iterator))
        c = int(next(iterator))
        adj[u].append((v, w, c))
        adj[v].append((u, w, c))

    # Arrays to store the best and second best distances for each node
    # min1[i]: Minimum distance to node i
    # col1[i]: The color of the last edge used to achieve min1[i]
    # min2[i]: Minimum distance to node i using a last edge color != col1[i]
    
    INF = float('inf')
    min1 = [INF] * (N + 1)
    col1 = [0] * (N + 1)   # 0 represents no color (start node)
    min2 = [INF] * (N + 1)

    # Priority Queue: stores tuples (distance, u, last_color)
    pq = []
    
    # Initialization for start node 1
    min1[1] = 0
    col1[1] = 0
    heapq.heappush(pq, (0, 1, 0))
    
    while pq:
        d, u, last_c = heapq.heappop(pq)
        
        # Pruning: Skip if this state is obsolete
        # If the popped distance corresponds to the best color but is worse than recorded min1, skip
        if last_c == col1[u]:
            if d > min1[u]:
                continue
        else:
            # If the popped distance corresponds to a different color, it must be competitive with min2
            if d > min2[u]:
                continue
        
        # Explore neighbors
        for v, w, c in adj[u]:
            # Constraint: Cannot use two consecutive links with the same frequency channel
            if c == last_c:
                continue
            
            new_dist = d + w
            updated = False
            
            # Logic to update min1 and min2 for node v
            if new_dist < min1[v]:
                if c != col1[v]:
                    # New path is better and has a different color than current best.
                    # Shift current best to second best.
                    min2[v] = min1[v]
                    min1[v] = new_dist
                    col1[v] = c
                    updated = True
                else:
                    # New path is better but has the same color as current best.
                    # Just update the best distance.
                    min1[v] = new_dist
                    # col1[v] remains c
                    updated = True
            
            elif new_dist < min2[v] and c != col1[v]:
                # Not better than best, but better than second best AND has a different color from best.
                min2[v] = new_dist
                updated = True
            
            if updated:
                heapq.heappush(pq, (new_dist, v, c))

    result = min1[N]
    if result == INF:
        print(-1)
    else:
        print(result)

if __name__ == '__main__':
    solve()