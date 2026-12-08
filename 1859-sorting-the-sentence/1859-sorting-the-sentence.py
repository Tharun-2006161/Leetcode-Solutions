class Solution:
    def sortSentence(self, s: str) -> str:
        s = s.split()
        st = [0] * len(s)
        for i in range(len(s)):
            t = s[i][-1]
            st[int(t) - 1] = s[i]
        res = ""
        for i in range(len(st)):
            j = 0
            while j < len(st[i]):
                if st[i][j].isalpha():
                    res += st[i][j]
                j += 1
            if i != len(st) - 1:
                res += " "
        return res