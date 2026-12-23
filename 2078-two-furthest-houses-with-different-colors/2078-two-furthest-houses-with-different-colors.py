class Solution:
    def maxDistance(self, colors: list[int]) -> int:
        def check(colors):
            i = 0
            j = 1
            c = 0
            ma = 0
            while i < len(colors):
                while j < len(colors):
                    if colors[i] != colors[j]:
                        ma = max(ma, j - i)
                    j += 1
                i += 1
            return ma
        ma = check(colors)
        colors.reverse()
        ma1 = check(colors)
        return max(ma, ma1)
        
