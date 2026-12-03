class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        cons_1 = 0
        ans = 0
        for num in nums:
            if num == 1:
                cons_1 += 1
            else:
                ans = max(cons_1, ans)
                cons_1 = 0
        return max(ans, cons_1)