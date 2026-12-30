class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) == 0:
            return 0

        start = 0
        seen = set(s[0])
        longest = 1

        for curr in range(1, len(s)):
            c = s[curr]

            if c not in seen:
                seen.add(c)
                longest = max(longest, len(seen))
            else:
                for i in range(start, len(s)):
                    cToRemove = s[i]
                    seen.remove(cToRemove)
                    start = i + 1
                    if cToRemove == c:
                        break
                seen.add(c)

        return longest
