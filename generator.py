import random

def generate_graph(n, m, filename):
    with open(filename, 'w') as f:
        f.write(f"{n} {m}\n")
        
        # 1. Crear un camino garantizado válido (alternando colores 1 y 2)
        for i in range(1, n):
            w = random.randint(1, 10)
            c = (i % 2) + 1  # Alterna entre color 1 y color 2
            f.write(f"{i} {i+1} {w} {c}\n")
            
        edges_left = m - (n - 1)
        
        # 2. Agregar conexiones "trampa" (ruido) para confundir a la IA
        for _ in range(edges_left):
            u = random.randint(1, n - 2)
            # Conectar hacia adelante para crear múltiples caminos posibles
            v = random.randint(u + 1, min(n, u + 50)) 
            w = random.randint(1, 100)
            c = random.randint(1, 5) # Pocos colores para forzar colisiones
            f.write(f"{u} {v} {w} {c}\n")
            
    print(f"Archivo {filename} generado exitosamente.")

if __name__ == "__main__":
    generate_graph(1000, 5000, "test_cases/4.in")
    generate_graph(200000, 200000, "test_cases/5.in") # El Killer Case