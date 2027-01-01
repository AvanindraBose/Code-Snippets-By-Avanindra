class Solution:
    def majorityElementTwo(self, nums):
        n = len(nums)
        maj1 = None
        maj2 = None
        cnt1 = 0
        cnt2 = 0
        ans = []

        for i in range(n):
            if nums[i] == maj1 :
                cnt1 += 1
            elif nums[i] == maj2 :
                cnt2 += 1
            elif cnt1 == 0:
                # problematic , I need a new candidate
                maj1 = nums[i]
                cnt1 = 1
            elif cnt2 == 0 :
                maj2 = nums[i]
                cnt2 = 1
            else :
                cnt1 -= 1
                cnt2 -= 1
        
        # verify whether they ar emajority elements or not

        freq1 = 0
        freq2 = 0

        for j in range(n):
            if nums[j] == maj1 :
                freq1 += 1
            elif nums[j] == maj2 :
                freq2 += 1
        
        if freq1 > n//3 :
            ans.append(maj1)
        
        if freq2 > n // 3 :
            ans.append(maj2)
        
        return ans