class Solution:
    def superEggDrop(self, k: int, n: int) -> int:
        
        dp = [0] * (k + 1)
        moves = 0

        while dp[k] < n:
            moves += 1
            
            for j in range(k, 0, -1):
                dp[j] = 1 + dp[j - 1] + dp[j]

        return moves