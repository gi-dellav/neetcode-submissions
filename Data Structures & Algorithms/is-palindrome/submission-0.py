class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = [ch.lower() for ch in s if ch.isalnum()]
        c = 0
        l = len(s)
        for x in s:
            c2 = len(s)-(c+1)
            if x != s[c2]:
                return False
            c += 1
        return True