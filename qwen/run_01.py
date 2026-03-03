import sys
import heapq

# Set recursion depth just in case, though iterative approach is used
sys.setrecursionlimit(200005)

def solve():
    # Use fast I/O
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

    adj = [[] for _ in range(N + 1)]
    
    for _ in range(M):
        u = int(next(iterator))
        v = int(next(iterator))
        w = int(next(iterator))
        c = int(next(iterator))
        adj[u].append((v, w, c))
        adj[v].append((u, w, c))

    # min1[i]: Minimum distance to node i
    # col1[i]: The color of the last edge used to achieve min1[i]
    # min2[i]: Minimum distance to node i using a last edge color != col1[i]
    
    INF = float('inf')
    min1 = [INF] * (N + 1)
    col1 = [0] * (N + 1)   # 0 represents no color (start node)
    min2 = [INF] * (N + 1)

    # Priority Queue: (distance, u, last_color)
    pq = []
    
    # Initialization for start node 1
    min1[1] = 0
    col1[1] = 0
    heapq.heappush(pq, (0, 1, 0))
    
    while pq:
        d, u, last_c = heapq.heappop(pq)
        
        # Pruning optimization:
        # If the popped distance is worse than the best known for this specific color context, skip.
        # Context 1: This path has color last_c == col1[u]. It should match min1[u].
        # Context 2: This path has color last_c != col1[u]. It should be <= min2[u].
        
        if last_c == col1[u]:
            if d > min1[u]:
                continue
        else:
            # If color differs from best, it must be competing for min2
            if d > min2[u]:
                continue
        
        # Explore neighbors
        for v, w, c in adj[u]:
            if c == last_c:
                continue # Constraint: Cannot use same consecutive color
            
            new_dist = d + w
            
            updated = False
            
            # Attempt to update v's best or second-best records
            if new_dist < min1[v]:
                if c != col1[v]:
                    # New best is a different color, shift old best to second best
                    min2[v] = min1[v]
                    min1[v] = new_dist
                    col1[v] = c
                    updated = True
                else:
                    # New best is same color as current best, just update value
                    min1[v] = new_dist
                    # col1[v] is already c
                    updated = True
            
            elif new_dist < min2[v] and c != col1[v]:
                # Not better than best, but better than second best and different color from best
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