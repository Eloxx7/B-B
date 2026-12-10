# Fundamentos de los Sistemas Inteligentes – Práctica 1

**Grupo:**
**Integrantes:** Carmelo Aidan Romero Pérez, Diego Ceballos Santana

## 1. Trabajo realizado

Se ha ampliado el código base con dos estrategias de búsqueda y con contabilidad de nodos, sin modificar las interfaces existentes (BFS y DFS siguen funcionando igual).

- **`PriorityQueue`** (`utils.py`): cola de prioridad que se usa como frontera. Su método `pop` devuelve el nodo con menor valor de la función clave `f`, aplicando `argmin` sobre una lista. Implementa `append`, `extend` (heredado de `Queue`), `pop` y `__len__`, igual que `FIFOQueue`. 
- **Ramificación y Acotación** (`b_and_b_graph_search`): llama a `graph_search` con una `PriorityQueue` cuya clave es `g`, es decir, `node.path_cost`. No ha sido necesario modificar `graph_search` para esta estrategia.
- **Ramificación y Acotación con subestimación** (`bb_h_graph_search`): igual que la anterior, pero con clave `f = g + h`, donde `h` es la distancia euclídea hasta el destino, ya incluida en el código base.
- **Contadores:** `generated` y `visited` se guardan como atributos de `Problem` y se reinician en cada llamada a `graph_search`. Este cambio no altera el comportamiento ni los resultados de BFS y DFS. `generated` cuenta el nodo inicial y todos los hijos devueltos por `expand`; `visited` cuenta cada nodo extraído de la frontera sobre el que se llama a `goal_test`, incluso si su estado ya estaba en `closed`.

## 2. Resultados

Cada celda indica **generados / visitados / coste total** y, debajo, la ruta de origen a destino.

| ID | Origen -> Destino | BFS | DFS | B&B | B&B + h |
|---|---|---|---|---|---|
| 1 | Arad -> Bucharest | 21 / 16 / 450<br>A-S-F-B | 18 / 10 / 733<br>A-T-L-M-D-C-P-B | 31 / 24 / 418<br>A-S-R-P-B | 16 / 6 / 418<br>A-S-R-P-B |
| 2 | Oradea -> Eforie | 45 / 43 / 730<br>O-S-F-B-U-H-E | 41 / 31 / 698<br>O-S-R-P-B-U-H-E | 43 / 40 / 698<br>O-S-R-P-B-U-H-E | 32 / 15 / 698<br>O-S-R-P-B-U-H-E |
| 3 | Giurgiu -> Zerind | 41 / 34 / 615<br>G-B-F-S-A-Z | 32 / 21 / 1284<br>G-B-F-S-R-P-C-D-M-L-T-A-Z | 41 / 35 / 583<br>G-B-P-R-S-A-Z | 26 / 12 / 583<br>G-B-P-R-S-A-Z |
| 4 | Neamt -> Dobreta | 32 / 26 / 765<br>N-I-V-U-B-P-C-D | 31 / 19 / 1151<br>N-I-V-U-B-F-S-R-P-C-D | 32 / 26 / 765<br>N-I-V-U-B-P-C-D | 23 / 12 / 765<br>N-I-V-U-B-P-C-D |
| 5 | Mehadia -> Fagaras | 31 / 23 / 520<br>M-D-C-R-S-F | 29 / 18 / 928<br>M-L-T-A-S-R-P-B-F | 36 / 27 / 520<br>M-D-C-R-S-F | 25 / 16 / 520<br>M-D-C-R-S-F |

*Tiempos de ejecución:* todas las búsquedas tardan entre **0,03** y **0,12 ms**. No son valores que se mantengan constantes a lo largo de las ejecuciones. 

## 3. Comparación de estrategias

- **B&B y B&B con subestimación devuelven siempre el mismo coste, el óptimo** (418, 698, 583, 765 y 520). Ese coste es siempre menor o igual que el de Amplitud y Profundidad.
- **La subestimación reduce el trabajo:** visita entre 2 y 4 veces menos nodos que B&B (por ejemplo, 24 -> 6 en la ruta 1 y 27 -> 16 en la ruta 5) sin perder optimalidad. La distancia euclídea nunca supera la distancia real por carretera, por lo que es admisible.
- **BFS** minimiza el número de pasos, no el coste. Fue subóptima en las rutas 1, 2 y 3 (450 frente a 418, 730 frente a 698, 615 frente a 583) y óptima en las rutas 4 y 5.
- **DFS** es la menos predecible: depende del orden de los vecinos. Fue óptima en la ruta 2 por casualidad, pero en la ruta 3 devolvió 1284, más del doble del óptimo (583).
- **B&B sin heurística** es óptimo pero explora muchos nodos, porque no tiene información sobre la dirección del objetivo.

## 4. Heurística que sobreestima

Se ha añadido una estrategia aparte, sin modificar `GPSProblem.h`, con clave **`f = g + 2·h`** (`h` = distancia euclídea). 

### Resultados:

| Ruta | Coste óptimo | Coste con 2·h | ¿Óptimo? | Visitados (B&B+h -> 2·h) |
|---|---|---|---|---|
| Arad -> Bucharest | 418 | 450 (A-S-F-B) | No | 6 -> 4 |
| Oradea -> Eforie | 698 | 730 (O-S-F-B-U-H-E) | No | 15 -> 7 |
| Giurgiu -> Zerind | 583 | 583 | Sí | 12 -> 7 |
| Neamt -> Dobreta | 765 | 765 | Sí | 12 -> 9 |
| Mehadia -> Fagaras | 520 | 520 | Sí | 16 -> 14 |

**Conclusión:** una heurística que sobreestima puede reducir el número de nodos, pero no garantiza una solución óptima. Tampoco falla siempre: en tres de las cinco rutas se obtuvo el coste óptimo.

