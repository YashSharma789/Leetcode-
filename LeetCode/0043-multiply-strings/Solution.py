class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        if num1 == "0" or num2 == "0":
            return "0"

        m, n = len(num1), len(num2)
        pos = [0] * (m + n)

        # Multiply from right to left (least significant digits first)
        for i in range(m - 1, -1, -1):
            d1 = ord(num1[i]) - ord("0")
            for j in range(n - 1, -1, -1):
                d2 = ord(num2[j]) - ord("0")

                total = d1 * d2 + pos[i + j + 1]
                pos[i + j + 1] = total % 10
                pos[i + j] += total // 10

        # Skip leading zeros and build the result string
        idx = 0
        while idx < len(pos) and pos[idx] == 0:
            idx += 1

        return "".join(str(digit) for digit in pos[idx:])