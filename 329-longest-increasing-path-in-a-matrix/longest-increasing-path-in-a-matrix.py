class Solution:
    def longestIncreasingPath(self, grid: list[list[int]]) -> int:
            R = len(grid)
            C = len(grid[0])
            memo = [[-1] * C for _ in range(R)]
        
            def dfs(r, c):
                if memo[r][c] != -1:
                    return memo[r][c]
                
                a = 0
                b = 0
                d = 0
                e = 0
        
                if ((r+1) < R) and (grid[r][c] < grid[r+1][c]):
                    a = dfs(r+1,c)
                if ((r-1) >= 0) and (grid[r][c] < grid[r-1][c]):
                    b = dfs(r-1,c)
                if ((c+1) < C) and (grid[r][c] < grid[r][c+1]):
                    d = dfs(r,c+1)
                if ((c-1) >= 0) and (grid[r][c] < grid[r][c-1]):
                    e = dfs(r,c-1)
        
                memo[r][c] = 1 + max(a,b,d,e)
        
                return memo[r][c]
        
            a = 0
            for i in range(R):
                for j in range(C):
                    a = max(a,dfs(i,j))
        
            return a 