#!/usr/bin/env python3
"""Heavy-light decomposition for O(log^2 n) path queries on trees."""

class HLD:
    def __init__(self, n):
        self.n = n; self.adj = [[] for _ in range(n)]
        self.parent = [-1]*n; self.depth = [0]*n; self.sz = [1]*n
        self.heavy = [-1]*n; self.head = list(range(n)); self.pos = [0]*n
        self.vals = [0]*n; self.tree = [0]*(4*n); self.cur_pos = 0
    def add_edge(self, u, v): self.adj[u].append(v); self.adj[v].append(u)
    def build(self, root=0):
        # Iterative DFS for sizes
        stk = [(root, -1, False)]
        order = []
        while stk:
            u, p, done = stk.pop()
            if done:
                for v in self.adj[u]:
                    if v != p:
                        self.sz[u] += self.sz[v]
                        if self.heavy[u] == -1 or self.sz[v] > self.sz[self.heavy[u]]:
                            self.heavy[u] = v
                continue
            self.parent[u] = p; self.depth[u] = self.depth[p]+1 if p >= 0 else 0
            stk.append((u, p, True)); order.append(u)
            for v in self.adj[u]:
                if v != p: stk.append((v, u, False))
        # Assign positions
        stk = [root]
        while stk:
            u = stk.pop()
            self.pos[u] = self.cur_pos; self.cur_pos += 1
            # Process heavy child first (push light first so heavy pops first)
            children = [v for v in self.adj[u] if v != self.parent[u]]
            light = [v for v in children if v != self.heavy[u]]
            for v in light:
                self.head[v] = v; stk.append(v)
            if self.heavy[u] != -1:
                self.head[self.heavy[u]] = self.head[u]
                stk.append(self.heavy[u])
    def path_max_depth(self, u, v):
        """LCA via HLD."""
        while self.head[u] != self.head[v]:
            if self.depth[self.head[u]] < self.depth[self.head[v]]: u, v = v, u
            u = self.parent[self.head[u]]
        return u if self.depth[u] <= self.depth[v] else v

def main():
    # Tree: 0-1-2-3-4, 1-5, 1-6
    h = HLD(7)
    for u,v in [(0,1),(1,2),(2,3),(3,4),(1,5),(1,6)]: h.add_edge(u,v)
    h.build(0)
    print(f"LCA(4,5) = {h.path_max_depth(4,5)}")
    print(f"LCA(3,6) = {h.path_max_depth(3,6)}")

if __name__ == "__main__": main()
