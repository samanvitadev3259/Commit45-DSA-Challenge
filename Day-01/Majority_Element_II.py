class Solution:
    def majorityElementTwo(self, nums):
        cnt1 = 0
        cnt2 = 0
        el1 = None
        el2 = None

        for i in range(len(nums)):
            if cnt1 == 0 and nums[i] != el2:
                cnt1 = 1
                el1 = nums[i]

            elif cnt2 == 0 and nums[i] != el1:
                cnt2 = 1
                el2 = nums[i]

            elif nums[i] == el1:
                cnt1 += 1

            elif nums[i] == el2:
                cnt2 += 1

            else:
                cnt1 -= 1
                cnt2 -= 1

        cnt1 = 0
        cnt2 = 0

        for i in range(len(nums)):
            if nums[i] == el1:
                cnt1 += 1
            elif nums[i] == el2:
                cnt2 += 1

        ans = []
        n = len(nums)

        if cnt1 > n // 3:
            ans.append(el1)

        if cnt2 > n // 3:
            ans.append(el2)

        return ans
