"""
grafo.py
Implementação de grafo por lista de adjacência com algoritmos:
- BFS
- DFS
- Dijkstra (usando heapq)
Complexidades:
BFS/DFS: O(V + E)
Dijkstra: O(E log V)
"""

from __future__ import annotations
from typing import Dict, List, Tuple, Any, Set, Optional
import heapq

class Graph:
    def __init__(self, directed: bool = False):
        self.adj: Dict[Any, List[Tuple[Any, float]]] = {}
        self.directed = directed

    def add_vertex(self, v: Any) -> None:
        if v not in self.adj:
            self.adj[v] = []

    def add_edge(self, u: Any, v: Any, weight: float = 1.0) -> None:
        self.add_vertex(u)
        self.add_vertex(v)
        self.adj[u].append((v, weight))
        if not self.directed:
            self.adj[v].append((u, weight))

    def vertices(self):
        return list(self.adj.keys())

    def bfs(self, start: Any) -> List[Any]:
        """Busca em largura — retorna ordem de visita."""
        if start not in self.adj: return []
        visited: Set[Any] = set()
        q: List[Any] = [start]
        visited.add(start)
        order: List[Any] = []
        while q:
            v = q.pop(0)
            order.append(v)
            for (nei, _) in self.adj[v]:
                if nei not in visited:
                    visited.add(nei)
                    q.append(nei)
        return order

    def dfs(self, start: Any) -> List[Any]:
        """Busca em profundidade (iterativa) — retorna ordem de visita."""
        if start not in self.adj: return []
        visited: Set[Any] = set()
        stack: List[Any] = [start]
        order: List[Any] = []
        while stack:
            v = stack.pop()
            if v in visited: continue
            visited.add(v)
            order.append(v)
            # push neighbors (to visit in natural order, reverse for stack)
            for (nei, _) in reversed(self.adj[v]):
                if nei not in visited:
                    stack.append(nei)
        return order

    def dijkstra(self, source: Any) -> Tuple[Dict[Any, float], Dict[Any, Optional[Any]]]:
        """Retorna distâncias e predecessor para cada vértice a partir de source."""
        dist: Dict[Any, float] = {v: float('inf') for v in self.adj}
        prev: Dict[Any, Optional[Any]] = {v: None for v in self.adj}
        if source not in self.adj:
            return dist, prev
        dist[source] = 0.0
        heap = [(0.0, source)]
        while heap:
            d, u = heapq.heappop(heap)
            if d > dist[u]:
                continue
            for (v, w) in self.adj[u]:
                alt = d + w
                if alt < dist[v]:
                    dist[v] = alt
                    prev[v] = u
                    heapq.heappush(heap, (alt, v))
        return dist, prev

    def shortest_path(self, source: Any, target: Any) -> List[Any]:
        dist, prev = self.dijkstra(source)
        if dist.get(target, float('inf')) == float('inf'):
            return []
        path: List[Any] = []
        u = target
        while u is not None:
            path.append(u)
            u = prev[u]
        return list(reversed(path))


if __name__ == "__main__":
    g = Graph()
    g.add_edge("A","B",1)
    g.add_edge("B","C",2)
    g.add_edge("A","C",4)
    print("BFS from A:", g.bfs("A"))
    print("DFS from A:", g.dfs("A"))
    print("Shortest A->C:", g.shortest_path("A","C"))
