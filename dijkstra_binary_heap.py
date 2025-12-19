import heapq
import sys

class DijkstraSolver:
    def __init__(self, vertices):
        self.vertices = vertices
        self.graph = {i: [] for i in range(vertices)}

    def add_edge(self, u, v, weight):
        if 0 <= u < self.vertices and 0 <= v < self.vertices:
            self.graph[u].append((v, weight))
            self.graph[v].append((u, weight)) # Assuming Undirected Graph, change if directed
        else:
            print(f"Error: Vertices must be between 0 and {self.vertices - 1}")

    def dijkstra(self, src):
        distances = {i: float('inf') for i in range(self.vertices)}
        distances[src] = 0
        
        # Priority queue to store (distance, vertex)
        pq = [(0, src)]
        
        print(f"\nFinding shortest paths from vertex {src}...")
        
        while pq:
            current_distance, current_vertex = heapq.heappop(pq)
            
            # If current distance is greater than already stored distance, skip
            if current_distance > distances[current_vertex]:
                continue
            
            for neighbor, weight in self.graph[current_vertex]:
                distance = current_distance + weight
                
                # If shorter path found
                if distance < distances[neighbor]:
                    distances[neighbor] = distance
                    heapq.heappush(pq, (distance, neighbor))
                    
        return distances

# Complexity Analysis:
# --------------------
# Time Complexity: O(E log V)
#   - Each vertex is pushed to PQ once: O(V log V)
#   - Each edge is relaxed once: O(E log V)
#   - Total: O((V + E) log V) -> O(E log V) for connected graphs since E >= V-1.
# Space Complexity: O(V + E)
#   - Adjacency list stores E edges and V vertices.
#   - PQ stores at most V vertices.

# Sample Input:
# -------------
# Enter number of vertices: 5
# Enter source vertex: 0
# Enter number of edges: 6
# Enter edge (u v w): 0 1 2
# Enter edge (u v w): 0 3 6
# Enter edge (u v w): 1 2 3
# Enter edge (u v w): 1 3 8
# Enter edge (u v w): 1 4 5
# Enter edge (u v w): 2 4 7

def main():
    print("--- Dijkstra's Algorithm using Binary Heap ---")
    
    try:
        V = int(input("Enter number of vertices: "))
        if V <= 0:
            print("Number of vertices must be positive.")
            return

        solver = DijkstraSolver(V)
        
        E_count = int(input("Enter number of edges: "))
        print("Enter edges in format 'u v w' (0-indexed starting vertex):")
        for _ in range(E_count):
            try:
                edge_input = input().split()
                if len(edge_input) != 3:
                    print("Invalid input. Expected 'u v w'. Skipping.")
                    continue
                    
                u, v, w = map(int, edge_input)
                solver.add_edge(u, v, w)
            except ValueError:
                print("Invalid input. Integers expected.")
        
        src = int(input(f"Enter source vertex (0 to {V-1}): "))
        if not (0 <= src < V):
             print(f"Source vertex must be between 0 and {V-1}.")
             return

        result = solver.dijkstra(src)
        
        print("\nShortest distances from source:")
        print("Vertex\tDistance")
        for i in range(V):
            dist = result[i] if result[i] != float('inf') else "Inf"
            print(f"{i}\t{dist}")
            
    except ValueError:
        print("Error: Invalid input format. Please enter integers.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
