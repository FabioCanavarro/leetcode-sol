class Solution:
    def longestCommonSubsequence(self, x: str, y: str) -> int:
        n, m = len(x), len(y)

        prev = [0] * (m + 1)
        cur = [0] * (m + 1)

        for i in range(1, n + 1):
            ch_x = x[i - 1]
            cur[0] = 0
            for j in range(1, m + 1):
                if ch_x == y[j - 1]:
                    cur[j] = 1 + prev[j - 1]
                else:
                    a = prev[j]
                    b = cur[j - 1]
                    cur[j] = a if a > b else b

            prev, cur = cur, prev

        return prev[m]