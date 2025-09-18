'''
Problem No : 14
Write a function to find the longest common prefix string amongst an array of strings.

If there is no common prefix, return an empty string "".
Input: strs = ["flower","flow","flight"]
Output: "fl"
'''



class Solution:
    def longestCommonPrefix(self, strs):
        if not strs: #is list is empty 
            return ""
        prefix = strs[0] #initially the first word of the list is the prefix
        

        for word in strs[1:]: #iterate through the list except the first word
            while not word.startswith(prefix):
                prefix = prefix[:-1]
                if not prefix: #checks if thr prefix word is empty
                    return ""
        return prefix
sol = Solution()
list = ["flower","flow","flight"]
print("The common prefix of the list is : ", sol.longestCommonPrefix(list))