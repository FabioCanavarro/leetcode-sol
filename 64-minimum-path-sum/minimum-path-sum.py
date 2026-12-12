class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:
        R = len(grid)
        C = len(grid[0])
        memo = [[-1] * C for _ in range(R)]

        def dfs(r, c):

            if (r,c) == (R-1,C-1):
                return grid[r][c]

            if memo[r][c] != -1:
                return memo[r][c]
            
            a = 9999999999999
            b = 9999999999999

            if (r+1) < R:
                a = dfs(r+1,c)
            if (c+1) < C:
                b = dfs(r,c+1)

            memo[r][c] = grid[r][c] + min(a,b)

            return memo[r][c]

        return dfs(0, 0)


