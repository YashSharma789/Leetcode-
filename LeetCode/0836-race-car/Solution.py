class Solution:
    def racecar(self, target: int) -> int:
        dp = [0] * (target + 1)

        for i in range(1, target + 1):
            k = i.bit_length()

            # Case 1: i == 2^k - 1 -> k consecutive 'A' instructions
            if i == (1 << k) - 1:
                dp[i] = k
                continue

            # Case 2: Overshoot to (2^k - 1), reverse ('R'), then cover remaining distance
            overshoot = (1 << k) - 1
            dp[i] = k + 1 + dp[overshoot - i]

            # Case 3: Accelerate (k - 1) times, reverse ('R'), accelerate j times
            # backward, reverse ('R') again, then cover remaining distance
            for j in range(k - 1):
                back_dist = (1 << (k - 1)) - (1 << j)
                dp[i] = min(dp[i], (k - 1) + 1 + j + 1 + dp[i - back_dist])

        return dp[target]