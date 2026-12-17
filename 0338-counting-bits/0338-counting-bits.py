class Solution:
    def countBits(self, n: int) -> list[int]:
        def ones(a):
            c = 0
            while a:
                a = a & (a - 1)
                c += 1
            return c
        ans = []
        for i in range(0, n + 1):
            ans.append(ones(i))
        return ans