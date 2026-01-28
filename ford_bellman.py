import numpy as np
import networkx as nx
big_m = 10**8

order = 6 #input("how many vertices?")
root = 0
a = [[0,1], [0,4], [1,2], [3, 2], [4,1], [4,2], [4,5], [5,1]]
cost = [2, 4, 6, -1, 3, -1, 4, 2, -2, -2]

graph = nx.DiGraph()
graph.add_nodes_from(range(order))
graph.add_edges_from(a)

for e in graph.edges:
    graph.edges[e]['weight'] = cost[list(graph.edges).index(e)]

for v in graph.nodes:
    graph.nodes[v]['potential'] = big_m
    graph.nodes[v]['p'] = -1

graph.nodes[root]['potential'] = 0
graph.nodes[root]['p'] = root

def main():
    state = True
    step_counter = 0

    while state:
        state, arc, weight = arc_loop(graph)

        if state:
            vertex_to_modify = arc[1]
            origin_vertex  = arc[0]
            graph.nodes[vertex_to_modify]['potential'] = graph.nodes[origin_vertex]['potential'] + weight
            graph.nodes[vertex_to_modify]['p'] = origin_vertex
        step_counter += 1

    final_potentials = [graph.nodes[v]['potential'] for v in graph.nodes]
    pathfinder = [graph.nodes[v]['p'] for v in graph.nodes]

    return(final_potentials, pathfinder, step_counter)

def arc_loop(G):
    for u , v in G.edges:
        pot_u = G.nodes[u]['potential']
        pot_v = G.nodes[v]['potential']
        weight = G.edges[u,v]['weight']

        if pot_v - pot_u > weight:
            return True, (u,v), weight
    return False , None, None

def ford_bellman(G):
    for i in range(1, order):
        step_counter
        for u , v in G.edges:
            pot_w = G.nodes[v]['potential']
            pot_v = G.nodes[u]['potential']
            cost = G.edges[(u,v)]['weight']
            if pot_w - pot_v > cost:
                G.nodes[v]['potential'] = pot_v + cost
                G.nodes[u]['p'] = G.nodes[u]

    pathfinder = [G.nodes[v]['p'] for v in list(G.nodes)]
    potential = [G.nodes[v]['potential'] for v in list(G.nodes)]

    return pathfinder, potential

order = []
def topological_ordering(G):
   
    if len(G.nodes) == 1:
        order.append(list(G.nodes)[0])
        return order
    root = root_finder(G)
    if root == None:
        return 'Cyclic'
    order.append(root)

    G.remove_node(root)

    return topological_ordering(G)
    

def root_finder(graf):
    
    ends = []
    for u, v in graf.edges:
        ends.append(v)
    for v in list(graf.nodes):
        if v not in ends:
            return v
    
dummy = nx.DiGraph()
dummy.add_node(0)
print(topological_ordering(graph))


    


                
#print(main())
#print(ford_bellman(graph))
