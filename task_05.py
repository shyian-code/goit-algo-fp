import uuid
import networkx as nx
import matplotlib.pyplot as plt
from collections import deque

class Node:
    def __init__(self, key, color="skyblue"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())

def add_edges(graph, node, pos, x=0, y=0, layer=1):
    if node is not None:
        graph.add_node(node.id, color=node.color, label=node.val)
        if node.left:
            graph.add_edge(node.id, node.left.id)
            l = x - 1 / 2 ** layer
            pos[node.left.id] = (l, y - 1)
            l = add_edges(graph, node.left, pos, x=l, y=y - 1, layer=layer + 1)
        if node.right:
            graph.add_edge(node.id, node.right.id)
            r = x + 1 / 2 ** layer
            pos[node.right.id] = (r, y - 1)
            r = add_edges(graph, node.right, pos, x=r, y=y - 1, layer=layer + 1)
    return graph

def draw_tree(tree_root, title="Tree"):
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    tree = add_edges(tree, tree_root, pos)
    
    colors = [node[1]['color'] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]['label'] for node in tree.nodes(data=True)}
    
    plt.figure(figsize=(8, 5))
    plt.title(title)
    nx.draw(tree, pos=pos, labels=labels, arrows=False, node_size=2500, node_color=colors)
    plt.show()

def generate_colors(n):
    colors = []
    r, g, b = 18, 150, 240
    step = 200 // n if n > 0 else 0
    for i in range(n):
        new_r = min(255, r + i * step)
        new_g = min(255, g + i * step)
        new_b = min(255, b + (i * step // 2))
        colors.append(f'#{new_r:02x}{new_g:02x}{new_b:02x}')
    return colors

def count_nodes(root):
    if not root: return 0
    return 1 + count_nodes(root.left) + count_nodes(root.right)

def dfs_visualize(root):
    if not root: return
    colors = generate_colors(count_nodes(root))
    stack = [root]
    visited_order = []
    
    while stack:
        node = stack.pop()
        if node:
            visited_order.append(node)
            if node.right: stack.append(node.right)
            if node.left: stack.append(node.left)
            
    for i, node in enumerate(visited_order):
        node.color = colors[i]
    draw_tree(root, "DFS Traversal")

def bfs_visualize(root):
    if not root: return
    colors = generate_colors(count_nodes(root))
    queue = deque([root])
    visited_order = []
    
    while queue:
        node = queue.popleft()
        if node:
            visited_order.append(node)
            if node.left: queue.append(node.left)
            if node.right: queue.append(node.right)
            
    for i, node in enumerate(visited_order):
        node.color = colors[i]
    draw_tree(root, "BFS Traversal")

def reset_colors(root):
    if not root: return
    root.color = "skyblue"
    reset_colors(root.left)
    reset_colors(root.right)

if __name__ == "__main__":
    root = Node(0)
    root.left = Node(4)
    root.left.left = Node(5)
    root.left.right = Node(10)
    root.right = Node(1)
    root.right.left = Node(3)
    
    dfs_visualize(root)
    reset_colors(root)
    bfs_visualize(root)