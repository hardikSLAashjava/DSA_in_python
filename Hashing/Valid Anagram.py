class Solution(object):
    def isAnagram(self, s, t):
        if len(s) != len(t):
                return False
            
        match = {}
        for i in t:
            match[i] = match.get(i,0) + 1
        
        for i in s:
            if i not in match or match[i] == 0:
                return False
            
            match[i] -= 1

        return True
