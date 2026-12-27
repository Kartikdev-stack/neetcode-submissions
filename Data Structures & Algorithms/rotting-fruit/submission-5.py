from collections import deque
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        fresh=0
        minutes=0

        queue = deque()

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 2:
                    queue.append((i,j))
                elif grid[i][j] == 1:
                    fresh+=1
        

        while queue and fresh > 0:
            size = len(queue)
            for _ in range(size):
                r, c = queue.popleft()

                directions = [(1,0), (-1,0), (0,1),(0,-1)]

                for dr, dc in directions:
                    nr = r + dr
                    nc = c + dc
                
                    if nr >=0 and nr < rows and nc >=0 and nc<cols and grid[nr][nc] == 1:
                        queue.append((nr,nc))
                        grid[nr][nc]=2         # visited
                        fresh-=1

            minutes+=1

        return minutes if fresh==0 else -1      

        



