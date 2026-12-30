from collections import defaultdict, deque
class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        graphs = defaultdict(list)
        indegree = [0] * numCourses
        result = []

        queue = deque()

        for a,b in prerequisites:
            graphs[b].append(a)
            indegree[a]+=1
        
        for i in range(numCourses):
            if indegree[i] == 0:
                queue.append(i)
        
        
        while queue:
            course = queue.popleft()
            result.append(course)

            for nxt in graphs[course]:
                indegree[nxt]-=1

                if indegree[nxt] == 0:
                    queue.append(nxt)
                
        
        return result if len(result) == numCourses else []

