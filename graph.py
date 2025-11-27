# graph.py

from collections import defaultdict, deque

class Graph:
    def __init__(self):
        self.adj = defaultdict(list)

    def load_from_am(self, filename):
        with open(filename, "r") as f:
            matrix = [list(map(int, line.split())) for line in f.readlines()]

        n = len(matrix)
        self.adj.clear()

        for i in range(n):
            for j in range(n):
                if matrix[i][j] == 1:
                    u = chr(ord('A') + i)
                    v = chr(ord('A') + j)
                    self.adj[u].append(v)

    def load_from_al(self, filename):
        self.adj.clear()
        with open(filename, "r") as f:
            for line in f:
                parts = line.split(":")
                u = parts[0].strip()
                neighbors = parts[1].split()
                for v in neighbors:
                    self.adj[u].append(v)

    def load_from_el(self, filename):
        self.adj.clear()
        with open(filename, "r") as f:
            for line in f:
                u, v = line.split()
                self.adj[u].append(v)

    def dfs(self, start):
        visited = set()
        result = []

        def dfs_recursive(u):
            if u in visited:
                return
            visited.add(u)
            result.append(u)
            for v in self.adj[u]:
                dfs_recursive(v)

        dfs_recursive(start)
        return result

    def bfs(self, start):
        visited = set()
        queue = deque([start])
        visited.add(start)
        result = []

        while queue:
            u = queue.popleft()
            result.append(u)
            for v in self.adj[u]:
                if v not in visited:
                    visited.add(v)
                    queue.append(v)

        return result
