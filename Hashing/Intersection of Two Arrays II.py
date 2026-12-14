class Solution(object):
    def intersect(self, nums1, nums2):
        count = {}

        for i in nums1:
            count[i] = count.get(i,0)+1
        result = []

        for num in nums2:
            if num in count and count[num]>0:
                result.append(num)
                count[num] -= 1
        return result