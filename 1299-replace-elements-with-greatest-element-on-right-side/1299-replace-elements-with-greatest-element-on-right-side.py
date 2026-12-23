class Solution:
    def replaceElements(self, arr: list[int]) -> list[int]:
        max_right = -1
        arr1 = [0] * len(arr)
        for i in range(len(arr) - 1, -1, -1):
            arr1[i] = max_right
            if arr[i] > max_right:
                max_right = arr[i]
                
           
        return arr1