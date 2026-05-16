import math

def euclidean_distance(node1, node2):
   #h(n) = sqrt((x1 - x2)^2 + (y1 - y2)^2)
    return math.sqrt((node1.x - node2.x) ** 2 + (node1.y - node2.y) ** 2)