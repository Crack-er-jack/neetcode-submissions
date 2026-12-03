class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        suffix_max = arr[-1]
        n = len(arr)
        for i in range(n-1,-1,-1):
            temp = arr[i]
            arr[i], suffix_max = suffix_max, max(temp, suffix_max)
        arr[-1] = -1
        return arr
