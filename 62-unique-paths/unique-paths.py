class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        if (m == 1) or (n == 1):
            return 1

        prev = [1 for _ in range(n)]
        cur = [0 for _ in range(n)]
        for _ in range(1,m):
            cur[0] = 1
            for j in range(1,n):
                cur[j] = prev[j] + cur[j-1]
            prev = cur
        return cur[-1]
 