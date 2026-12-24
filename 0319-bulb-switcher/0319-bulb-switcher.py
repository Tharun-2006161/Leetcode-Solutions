class Solution:
    def bulbSwitch(self, n: int) -> int:
        # res = [1] * n
        # for i in range(len(res)):
        #     if i % 2 != 0:
        #         res[i] = 0
        # for i in range(2, len(res), 3):
        #     if res[i] == 0:
        #         res[i] = 1
        #     elif res[i] == 1:
        #         res[i] = 0
        # if n > 3:
        #     n = n - 3
        #     for i in range(2, len(res), 3):
        #         if n % 2 != 0:
        #             if res[i] == 0:
        #                 res[i] = 1
        #             elif res[i] == 1:
        #                 res[i] = 0

        # cnt = 0
        # for i in range(len(res)):
        #     if res[i] == 1:
        #         cnt += 1
        # return cnt
        return int(n ** 0.5)