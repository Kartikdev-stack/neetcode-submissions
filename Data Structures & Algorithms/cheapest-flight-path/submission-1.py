from collections import defaultdict
import heapq

class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
            graph = defaultdict(list)
        
            for u,v,w in flights:
                graph[u].append((v,w))
            
            heap = [(0, src, 0)]  # ( cost, source city, flights_used)

            best_used = [float('inf')] * n
            while heap:
                cost, city, flights_used = heapq.heappop(heap)
                
                if city == dst:
                    return cost
                
                if flights_used >= best_used[city]:
                    continue
                best_used[city] = flights_used

                if flights_used >= k+1:
                    continue

                for nxt, cst in graph[city]:
                    heapq.heappush(heap, (cost + cst, nxt, flights_used+1))
            
        
            return -1
