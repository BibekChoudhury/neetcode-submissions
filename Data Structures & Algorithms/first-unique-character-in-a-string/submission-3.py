class Solution:
    def firstUniqChar(self, s: str) -> int:
        char = {}
        for ch in s:
            if ch in char:
                char[ch] = char[ch] + 1
            else:
                char[ch] = 1
        for i, ch in enumerate(s):
            if char[ch] == 1:
                return i
        return -1

        