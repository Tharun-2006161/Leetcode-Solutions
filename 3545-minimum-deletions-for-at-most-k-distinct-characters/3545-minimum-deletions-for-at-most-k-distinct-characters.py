class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        mpp = {}
        for i in s:
            mpp[i] = mpp.get(i, 0) + 1
        if len(mpp) == k:
            return 0
        ct = sorted(mpp.items(), key = lambda x : x[1])
        i = 0
        cnt = 0
        
        while len(ct) > k:
            s = ct.pop(i)
            cnt += s[1]
        print(ct)
        return cnt