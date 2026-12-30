class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {}
        start = 0
        longest = 0
        for r, c in enumerate(s):
            count[c] = count.get(c, 0) + 1
            maxf = max(count.values())        # most frequent char in window
            if (r - start + 1) - maxf > k:    # too many non-dominant chars
                count[s[start]] -= 1
                start += 1
            longest = max(longest, r - start + 1)
        return longest