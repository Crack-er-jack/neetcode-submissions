class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        val_index = {}
        n = len(nums)
        for i in range(n):
            if nums[i] == val:
                val_index[i] = True
        k = n - len(val_index)
        r = n-1
        for index in val_index:
            if index < k:
                while r in val_index:
                    r -= 1
                # print('swapping', index, r)
                nums[index], nums[r] = nums[r], nums[index]
                r -= 1
        # print(nums)
        return k
