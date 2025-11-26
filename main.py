import sys, matplotlib.pyplot as plt, networkx as nx
from matplotlib.patches import FancyArrowPatch

# === Definición del DFA ===
states = {"q0", "q1", "q2", "q3"}  # Los 4 estados
alphabet = {"0", "1"}  # Alfabeto
# Definición de la función de transición (delta)
delta = {
    ("q0", "1"): "q1", 
    ("q0", "0"): "q3", 
    ("q1", "0"): "q2", 
    ("q1", "1"): "q3", 
    ("q2", "0"): "q3", 
    ("q2", "1"): "q3", 
    ("q3", "0"): "q3",  
    ("q3", "1"): "q3"   
}

q0, F = "q0", {"q2"}  # Estado inicial y estado de aceptación

# === Simulación ===
def run(s):
    q, steps = q0, [q0]
    for i, ch in enumerate(s):
        if (q, ch) not in delta: 
            raise ValueError(f"Sin transición desde {q} con '{ch}' en pos {i}")
        q = delta[(q, ch)]  # Obtener el siguiente estado
        steps.append(q)
    return steps, steps[-1] in F  # Regresa los pasos y si el estado final es de aceptación

# === Grafo y Layout ===
G = nx.MultiDiGraph()  # Crear un grafo dirigido múltiple
G.add_nodes_from(states)  # Añadir los nodos (estados)

# Añadir las transiciones al grafo
for (q, a), p in delta.items():
    G.add_edge(q, p, key=a, label=a)

pos = nx.spring_layout(G, seed=7)  # Posiciones de los nodos para el grafo

# === Dibujo por paso ===
def _mid(p1, p2, o=0.10):
    (x1, y1), (x2, y2) = p1, p2
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    dx, dy = x2 - x1, y2 - y1
    nx_, ny_ = -dy, dx
    L = (nx_**2 + ny_**2)**0.5 or 1
    return mx + o * nx_ / L, my + o * ny_ / L

# Dibujo del paso
def draw_step(current, idx, sym=None):
    plt.clf()
    nodes = list(G.nodes())
    nx.draw_networkx_nodes(G, pos, nodelist=nodes, node_size=[900 if n == current else 600 for n in nodes], linewidths=[3 if n in F else 1 for n in nodes], edgecolors="black")
    nx.draw_networkx_labels(G, pos)
    seen = {}
    for u, v, k, d in G.edges(keys=True, data=True):
        if u == v:
            x, y = pos[u]
            plt.gca().add_patch(FancyArrowPatch((x, y), (x + 1e-4, y + 1e-4), connectionstyle="arc3,rad=0.45", arrowstyle='-|>', mutation_scale=18))
            plt.text(x, y + 0.18, d['label'], fontsize=11, ha='center')
            continue
        i = seen.get((u, v), 0)
        seen[(u, v)] = i + 1
        rad = 0.25 if i % 2 == 0 else -0.25
        nx.draw_networkx_edges(G, pos, edgelist=[(u, v)], connectionstyle=f"arc3,rad={rad}", arrows=True, arrowstyle='-|>', arrowsize=20)
        lx, ly = _mid(pos[u], pos[v], 0.10 if i % 2 == 0 else -0.10)
        plt.text(lx, ly, d['label'], fontsize=11, ha='center', va='center')
    plt.axis('off')
    plt.title(f"Paso {idx}: {current}" + (f" | '{sym}'" if sym else ""))
    plt.draw()

# === main ===
if __name__ == '__main__':
    s = sys.argv[1] if len(sys.argv) > 1 else input("Cadena (0/1): ").strip()
    try:
        steps, ok = run(s)
        print("ACEPTA" if ok else "RECHAZA", f"(estado final: {steps[-1]})")
        
        # Mostrar el gráfico sin usar el modo interactivo
        draw_step(steps[0], 0)
        for i, ch in enumerate(s, 1):
            draw_step(steps[i], i, ch)
        
        plt.show()  # Mostrar la imagen al final
    except Exception as e:
        print("RECHAZA:", e)
<<<<<<< HEAD
        
        


=======
>>>>>>> 1dcb57a9626f14ef1f352329285b9e3e7e4161c7
