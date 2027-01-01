class Solution:
    def maxSubArray(self, nums):
        maxi = nums[0]
        sum = 0

        for i in range(len(nums)):
            sum += nums[i]

            maxi = max(maxi, sum)

            if sum < 0:
                sum = 0

        return maxi
