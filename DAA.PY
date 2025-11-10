import tkinter as tk
from tkinter import messagebox
import networkx as nx
import matplotlib.pyplot as plt
import heapq

# ------------------ Algorithms ------------------ #
def dijkstra(graph, start):
    pq = [(0, start)]
    dist = {node: float('inf') for node in graph}
    dist[start] = 0
    parent = {start: None}

    while pq:
        d, node = heapq.heappop(pq)
        for neighbor, weight in graph[node].items():
            if d + weight < dist[neighbor]:
                dist[neighbor] = d + weight
                parent[neighbor] = node
                heapq.heappush(pq, (dist[neighbor], neighbor))
    return dist, parent


def prims(graph, start):
    visited = set()
    pq = [(0, start, None)]
    mst = []
    total_cost = 0

    while pq:
        cost, node, parent = heapq.heappop(pq)
        if node in visited:
            continue
        visited.add(node)
        if parent is not None:
            mst.append((parent, node, cost))
            total_cost += cost
        for neighbor, weight in graph[node].items():
            if neighbor not in visited:
                heapq.heappush(pq, (weight, neighbor, node))
    return mst, total_cost


def kruskal(nodes, edges):
    parent = {n: n for n in nodes}

    def find(u):
        while parent[u] != u:
            parent[u] = parent[parent[u]]
            u = parent[u]
        return u

    def union(u, v):
        root_u, root_v = find(u), find(v)
        if root_u != root_v:
            parent[root_v] = root_u

    edges.sort(key=lambda x: x[2])
    mst, total = [], 0
    for u, v, w in edges:
        if find(u) != find(v):
            union(u, v)
            mst.append((u, v, w))
            total += w
    return mst, total

# ------------------ GUI APP ------------------ #
class GraphApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Graph Algorithm Visualizer")
        self.graph = nx.Graph()
        self.edges = []

        # Frame
        frame = tk.Frame(root, padx=10, pady=10)
        frame.pack()

        # Input Fields
        tk.Label(frame, text="Node 1:").grid(row=0, column=0)
        tk.Label(frame, text="Node 2:").grid(row=1, column=0)
        tk.Label(frame, text="Weight:").grid(row=2, column=0)
        tk.Label(frame, text="Start Node:").grid(row=3, column=0)

        self.node1 = tk.Entry(frame)
        self.node2 = tk.Entry(frame)
        self.weight = tk.Entry(frame)
        self.start_node = tk.Entry(frame)

        self.node1.grid(row=0, column=1)
        self.node2.grid(row=1, column=1)
        self.weight.grid(row=2, column=1)
        self.start_node.grid(row=3, column=1)

        # Buttons
        tk.Button(frame, text="Add Edge", command=self.add_edge).grid(row=4, column=0, pady=5)
        tk.Button(frame, text="Show Graph", command=self.show_graph).grid(row=4, column=1)
        tk.Button(frame, text="Run Dijkstra", command=self.run_dijkstra).grid(row=5, column=0, pady=5)
        tk.Button(frame, text="Run Prim", command=self.run_prim).grid(row=5, column=1)
        tk.Button(frame, text="Run Kruskal", command=self.run_kruskal).grid(row=6, column=0, columnspan=2, pady=5)

    def add_edge(self):
        u = self.node1.get().strip()
        v = self.node2.get().strip()
        try:
            w = float(self.weight.get())
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid weight.")
            return

        if u and v:
            self.graph.add_edge(u, v, weight=w)
            self.edges.append((u, v, w))
            messagebox.showinfo("Added", f"Edge added: {u} -- {v} ({w})")
        else:
            messagebox.showerror("Error", "Enter both nodes.")

    def show_graph(self):
        pos = nx.spring_layout(self.graph)
        weights = nx.get_edge_attributes(self.graph, 'weight')
        nx.draw(self.graph, pos, with_labels=True, node_color='skyblue', node_size=700, font_size=10)
        nx.draw_networkx_edge_labels(self.graph, pos, edge_labels=weights)
        plt.title("Current Graph")
        plt.show()

    def run_dijkstra(self):
        start = self.start_node.get().strip()
        if not start:
            messagebox.showerror("Error", "Enter a start node.")
            return
        graph_dict = {n: {nbr: d['weight'] for nbr, d in self.graph[n].items()} for n in self.graph}
        dist, parent = dijkstra(graph_dict, start)
        messagebox.showinfo("Dijkstra Result", f"Shortest distances:\n{dist}")

    def run_prim(self):
        start = self.start_node.get().strip()
        if not start:
            messagebox.showerror("Error", "Enter a start node.")
            return
        graph_dict = {n: {nbr: d['weight'] for nbr, d in self.graph[n].items()} for n in self.graph}
        mst, cost = prims(graph_dict, start)
        self.display_mst(mst, "Prim's MST", cost)

    def run_kruskal(self):
        mst, cost = kruskal(list(self.graph.nodes()), self.edges)
        self.display_mst(mst, "Kruskal's MST", cost)

    def display_mst(self, mst, title, cost):
        mst_graph = nx.Graph()
        mst_graph.add_weighted_edges_from(mst)
        pos = nx.spring_layout(mst_graph)
        weights = nx.get_edge_attributes(mst_graph, 'weight')
        nx.draw(mst_graph, pos, with_labels=True, node_color='lightgreen', node_size=700)
        nx.draw_networkx_edge_labels(mst_graph, pos, edge_labels=weights)
        plt.title(f"{title} (Cost: {cost})")
        plt.show()
        messagebox.showinfo(title, f"MST edges:\n{mst}\nTotal Cost: {cost}")

# ------------------ Run App ------------------ #
if __name__ == "__main__":
    root = tk.Tk()
    app = GraphApp(root)
    root.mainloop()
