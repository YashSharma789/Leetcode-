from collections import Counter


class Solution:
    def findSubstring(self, s: str, words: list[str]) -> list[int]:
        if not s or not words:
            return []

        word_len = len(words[0])
        num_words = len(words)
        total_len = word_len * num_words
        target = Counter(words)
        result: list[int] = []

        for i in range(len(s) - total_len + 1):
            sub = s[i : i + total_len]
            seen = Counter(sub[j : j + word_len] for j in range(0, total_len, word_len))
            if seen == target:
                result.append(i)

        return result