from collections import Counter

class Solution(object):
    def minWindow(self, s, t):

        if not s or not t:
            return ""

        need = Counter(t)
        window = {}

        have = 0
        needCount = len(need)

        left = 0
        result = [-1, -1]
        minLen = float("inf")

        for right in range(len(s)):

            char = s[right]
            window[char] = window.get(char, 0) + 1

            # Must be INSIDE the for loop
            if char in need and window[char] == need[char]:
                have += 1

            while have == needCount:

                if right - left + 1 < minLen:
                    minLen = right - left + 1
                    result = [left, right]

                window[s[left]] -= 1

                if s[left] in need and window[s[left]] < need[s[left]]:
                    have -= 1

                left += 1

        left, right = result

        return s[left:right + 1] if minLen != float("inf") else ""