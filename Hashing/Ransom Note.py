class Solution(object):
    def canConstruct(self, ransomNote, magazine):
        match = {}
        for i in magazine:
            match[i] = match.get(i,0) + 1
        
        for i in ransomNote:
            if i not in match or match[i] == 0:
                return False

            match[i] -= 1

        return True
