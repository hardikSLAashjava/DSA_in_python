class Solution(object):
    def intersection(self, nums1, nums2):
        l =[]
        
        s = set(nums2)
        for i in nums1:
            if i in s and i not in l:
                l.append(i)

        return l  
        