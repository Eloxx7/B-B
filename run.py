# Search methods

import search
from time import perf_counter
cities = [['A','B'],['O','E'],['G','Z'],['N','D'],['M','F']]
for city in cities:
    ab = search.GPSProblem(city[0], city[1]
                       , search.romania)
    print(f"Ruta: {city[0]}->{city[1]}")
    start = perf_counter()
    nodes = search.depth_first_graph_search(ab)
    end = perf_counter()
    print(f"Algoritmo: DFS          Camino: {"-".join(list(reversed([node.state for node in nodes.path()]))):<16} Coste total: {nodes.path_cost:<6} Nodos visitados: {ab.visited:<3} Nodos generados: {ab.generated:<3} Tiempo total: {(end - start) * 1000:.4f} ms")
    start = perf_counter()
    nodes = search.breadth_first_graph_search(ab)
    end = perf_counter()
    print(f"Algoritmo: BFS          Camino: {"-".join(list(reversed([node.state for node in nodes.path()]))):<16} Coste total: {nodes.path_cost:<6} Nodos visitados: {ab.visited:<3} Nodos generados: {ab.generated:<3} Tiempo total: {(end - start) * 1000:.4f} ms")
    start = perf_counter()
    nodes = search.b_and_b_graph_search(ab)
    end = perf_counter()
    print(f"Algoritmo: B&B          Camino: {"-".join(list(reversed([node.state for node in nodes.path()]))):<16} Coste total: {nodes.path_cost:<6} Nodos visitados: {ab.visited:<3} Nodos generados: {ab.generated:<3} Tiempo total: {(end - start) * 1000:.4f} ms")
    start = perf_counter()
    nodes = search.bb_h_graph_search(ab)
    end = perf_counter()
    print(f"Algoritmo: B&B+h        Camino: {"-".join(list(reversed([node.state for node in nodes.path()]))):<16} Coste total: {nodes.path_cost:<6} Nodos visitados: {ab.visited:<3} Nodos generados: {ab.generated:<3} Tiempo total: {(end - start) * 1000:.4f} ms")
    start = perf_counter()
    nodes = search.bb_h_overstimated_graph_search(ab)
    end = perf_counter()
    print(f"Algoritmo: B&B Over     Camino: {"-".join(list(reversed([node.state for node in nodes.path()]))):<16} Coste total: {nodes.path_cost:<6} Nodos visitados: {ab.visited:<3} Nodos generados: {ab.generated:<3} Tiempo total: {(end - start) * 1000:.4f} ms")

# Result:
# [<Node B>, <Node P>, <Node R>, <Node S>, <Node A>] : 101 + 97 + 80 + 140 = 418
# [<Node B>, <Node F>, <Node S>, <Node A>] : 211 + 99 + 140 = 450
