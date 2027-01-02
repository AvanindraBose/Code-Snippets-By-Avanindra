class Solution:
    def threeSum(self, nums: list) -> list[list]:
        n = len(nums)
        nums.sort()
        ans = []
        print(nums)

        # 2 Pointers Approach

        for i in range(n) :
            if i > 0 and nums[i] == nums[i-1] : 
                continue
            j = i+1
            k = n-1
            
            while j < k :
                
                summ = nums[i] + nums[j] + nums[k]

                if summ < 0 :
                    # I need higher values
                    j += 1
                elif summ > 0 :
                    # I need lower values
                    k -= 1
                else :
                    # summ == 0
                    triplet = [nums[i],nums[j],nums[k]]
                    ans.append(triplet)
                    j +=1
                    k -= 1

                    while j < k and nums[j] == nums[j-1] :
                        j += 1
                    while j < k and nums[k] == nums[k+1]:
                        k -= 1
            
        return ans