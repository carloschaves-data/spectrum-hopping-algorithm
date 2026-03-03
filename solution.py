import heapq
import sys

def solve():
    # Lectura rápida para Python
    input_data = sys.stdin.read().split()
    if not input_data: return
    it = iter(input_data)
    
    N = int(next(it))
    M = int(next(it))
    
    adj = [[] for _ in range(N + 1)]
    for _ in range(M):
        u, v, w, c = int(next(it)), int(next(it)), int(next(it)), int(next(it))
        adj[u].append((v, w, c))
        adj[v].append((u, w, c))

    # dists[u] guardará los 2 mejores (distancia, color)
    # Esto es lo que hace que sea O(M log M) y pase el límite
    dists = [[] for _ in range(N + 1)]
    pq = [(0, 1, -1)] # (distancia, nodo, color_previo)

    while pq:
        d, u, last_c = heapq.heappop(pq)

        # Si ya tenemos 2 mejores distancias con colores distintos, saltar
        skip = False
        for d_prev, c_prev in dists[u]:
            if c_prev == last_c:
                if d > d_prev: skip = True
                break
        if skip: continue
        
        # Si ya llegamos a N, esta es la respuesta mínima global
        if u == N:
            print(d)
            return

        # Guardar el estado actual si es útil
        if len(dists[u]) < 2:
            dists[u].append((d, last_c))
        
        for v, w, c_next in adj[u]:
            if c_next != last_c:
                new_d = d + w
                # Solo pushear si v no tiene ya 2 mejores distancias
                # que hagan que este camino sea irrelevante
                if len(dists[v]) < 2 or new_d < max(d_v for d_v, c_v in dists[v]):
                    heapq.heappush(pq, (new_d, v, c_next))

    print("-1")

if __name__ == "__main__":
    solve()