import heapq
from heuristic import euclidean_distance

def build_path(previous, current_place):
#backtrack from goal to start
    path = []

    while current_place is not None:
        path.append(current_place)
        current_place = previous.get(current_place)

    path.reverse()
    return path

#main search algorithm
def astar_search(graph, start_place, destination):
    start_node = graph.nodes[start_place]
    goal_node = graph.nodes[destination]

    # priority queue STORING (estimated_total_cost, place_name)
    open_queue = []
    heapq.heappush(open_queue, (0, start_place))

    # actual distance from start to each place
    distance_from_start = {place: float('inf') for place in graph.nodes}
    distance_from_start[start_place] = 0

    previous_place = {start_place: None}

    explored_count = 0

    while open_queue:
        current_f_value, current_place = heapq.heappop(open_queue)
        explored_count += 1

        # if destination
        if current_place == destination:
            final_path = build_path(previous_place, current_place)
            total_cost = distance_from_start[destination]
            return final_path, total_cost, explored_count

        for neighbor, travel_cost in graph.edges[current_place]:

            new_distance = distance_from_start[current_place] + travel_cost

            # compare to find shorter distance
            if new_distance < distance_from_start[neighbor]:

                distance_from_start[neighbor] = new_distance
                previous_place[neighbor] = current_place

                neighbor_node = graph.nodes[neighbor]

                estimated_remaining = euclidean_distance(neighbor_node, goal_node)

                final_estimated_cost = new_distance + estimated_remaining

                heapq.heappush(open_queue, (final_estimated_cost, neighbor))

    return None, float('inf'), explored_count