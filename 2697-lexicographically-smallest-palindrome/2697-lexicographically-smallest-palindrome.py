class Solution:
    def makeSmallestPalindrome(self, s: str) -> str:
        s = list(s)
        i = 0
        j = len(s) - 1
        while i < j:
            if ord(s[i]) < ord(s[j]):
                s[j] = s[i]
            elif ord(s[i]) > ord(s[j]):
                s[i] = s[j]
            i += 1
            j -= 1
        return "".join(s)