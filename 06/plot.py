import sys

import networkx as nx
import matplotlib.pyplot as plt
from networkx.drawing.nx_agraph import graphviz_layout


grid = nx.Graph()
for line in (l.strip() for l in sys.stdin.readlines()):
    n1,ns_ = line.split('-')
    ns = ns_.split(',')
    for n2 in ns:
        grid.add_edge(n1, n2)

graphpos = graphviz_layout(grid)
nx.draw(grid, graphpos, node_size=400, node_color='#AADDDD')
nx.draw_networkx_labels(grid, graphpos, {n:f'{n}' for n in grid.nodes()}, font_size=10)
nx.drawing.nx_pydot.write_dot(grid, "debug.dot")
plt.show()
