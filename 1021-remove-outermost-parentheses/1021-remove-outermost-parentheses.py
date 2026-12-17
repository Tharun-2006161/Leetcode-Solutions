class Solution:
    def removeOuterParentheses(self, s: str) -> str:
        res = list(s)
        i = 0
        j = 0
        ans = ""
        c = 0
        while i < len(res) and j < len(res):
            if res[j] == "(":
                c += 1
            elif res[j] == ")":
                c -= 1
            if c == 0:
                ans += "".join(res[i + 1: j])
                i = j
                i += 1
            j += 1
        
        return ans
