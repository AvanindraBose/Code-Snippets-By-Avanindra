class Solution:
    def maxSubArray(self, nums):
        # Also known as maximum subarray sum
        n = len(nums)
        curr_sum = 0
        max_summ = -float('inf')

        for i in range(n) :
            curr_sum += nums[i]
            max_summ = max(max_summ,curr_sum)
            if curr_sum < 0 :
                curr_sum = 0
        
        return max_summ