class Solution(object):
    def isIsomorphic(self, s, t):
       match = {}
       reverse = {}

       for i in range(len(s)):

        if s[i] in match:
            if match[s[i]] != t[i]:
                return False
                
        if t[i] in reverse:
            if reverse[t[i]] != s[i]:
                return False
            
        match[s[i]] = t[i]
        reverse[t[i]] = s[i]
       return True
