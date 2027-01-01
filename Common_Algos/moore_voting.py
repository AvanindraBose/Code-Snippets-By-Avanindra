class Solution:
    def majorityElement(self, nums):
        # moore voting algorithm
        candidate = nums[0]
        cnt = 1
        n = len(nums)

        for i,num in enumerate(nums,start=1):
            if num != candidate:
                cnt -= 1
            else :
                cnt += 1
            
            if cnt == 0 :
                # new candidate found
                candidate = num
                cnt = 1
        
        return candidate