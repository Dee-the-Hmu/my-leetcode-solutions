class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        d = {}
        
        for char in s:
            d[char] = d.get(char, 0) + 1

        for char in t:
            if char not in d:
                return False

            d[char] = d[char] - 1

            if d[char] == 0:
                del d[char]

        if not d:
            return True
        return False
        