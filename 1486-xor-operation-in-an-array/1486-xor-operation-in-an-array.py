class Solution:
    def xorOperation(self, n: int, start: int) -> int:
        arr = []
        for i in range(n):
            arr.append(start + 2 * i)
        res = 0
        for i in range(len(arr)):
            res ^= arr[i]
        return res