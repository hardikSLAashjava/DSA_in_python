class Solution(object):
    def containsDuplicate(self, nums):
        count = {}

        for i in nums:
            count[i] = count.get(i,0) + 1
        
        for i in count.values():
            if i != 1:
                return True
        return False

        