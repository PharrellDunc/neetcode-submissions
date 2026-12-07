class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        result = nums[0]
        mins = nums[0]
        maxs = nums[0]

        for i in range(1, len(nums)):
            num = nums[i]

            temp = min(num, maxs * num, mins * num)
            maxs = max(num, maxs*num, mins*num)
            mins = temp
            result = max(result, maxs)
        
        return result
        