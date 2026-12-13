class Solution:
    def longestCommonSubsequence(self, x: str, y: str) -> int:
        # Most brute force way lol with memo
        n, m = len(x), len(y)
        memo = [[-1] * m for _ in range(n)]
        def dfs_memo(i,j):
            if ((i) >= len(x)) or ((j) >= len(y)):
                return 0

            if memo[i][j] != -1:
                return memo[i][j]

            if x[i] == y[j]:
                memo[i][j] = 1 + dfs_memo(i+1, j+1)
                return memo[i][j]
            else:
                a = dfs_memo(i+1,j)
                b = dfs_memo(i,j+1)
                memo[i][j] = max(a,b)
                return memo[i][j]

        return dfs_memo(0,0)