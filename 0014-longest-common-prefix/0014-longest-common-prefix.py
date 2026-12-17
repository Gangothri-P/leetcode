class Solution(object):
    def longestCommonPrefix(self, strs):
        if not strs:
            return ""
        
        # Start by assuming the entire first string is the common prefix
        prefix = strs[0]
        
        for s in strs[1:]:
            # Shorten the prefix until it matches the start of the current string
            while not s.startswith(prefix):
                prefix = prefix[:-1]
                if not prefix:
                    return ""
                    
        return prefix
