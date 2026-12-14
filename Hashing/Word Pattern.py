class Solution(object):
    def wordPattern(self, pattern, s):
        match = {}
        reverse = {}
        
        words = s.split()
        if len(words) != len(pattern):
            return False
            
        for i in range(len(pattern)):
            if pattern[i] in match:
                if match[pattern[i]] != words[i]:
                    return False
            
            if words[i] in reverse:
                if reverse[words[i]] != pattern[i]:
                    return False
            
            match[pattern[i]] = words[i]
            reverse[words[i]] = pattern[i]
        return True
        