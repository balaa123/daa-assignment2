from q1 import perm


def tsp_bruteforce(dist):
    n = len(dist)
    cities = list(range(1, n))        
    best_cost = float("inf")
    best_path = None
    for p in perm(cities):
        path = (0,) + p + (0,)        
        cost = 0
        valid = True
        for i in range(n):             
            c = dist[path[i]][path[i + 1]]
            if c < 0:                   
                valid = False
                break
            cost += c
        if valid and cost < best_cost:
            best_cost, best_path = cost, path
    return best_cost, best_path

