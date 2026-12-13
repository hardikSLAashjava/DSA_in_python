class Solution(object):
    def firstUniqChar(self, s):
        count = {}

        for i in s:
            count[i] = count.get(i,0) + 1
            
            
        for i in s:
            if count[i] == 1:
                return s.index(i)
           
        return -1