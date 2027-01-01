class Solution:
    def majorityElement(self, v):
        cnt = 0
        el = 0

        for i in range(len(v)):
            if cnt == 0:
                cnt = 1
                el = v[i]

            elif v[i] == el:
                cnt += 1

            else:
                cnt -= 1

        cnt1 = 0

        for i in range(len(v)):
            if v[i] == el:
                cnt1 += 1

        if cnt1 > len(v) // 2:
            return el

        return -1
