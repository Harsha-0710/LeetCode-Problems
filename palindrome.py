'''
Problem 9 : Given an integer x, return true if x is a palindrome, and false otherwise.
Input: x = 121
Output: true
Explanation: 121 reads as 121 from left to right and from right to left.

'''

class Solution(object):
    def isPalindrome(self, x):
        input_str = str(x) #Converting any data type into string
        return input_str == input_str[::-1]
sol = Solution() #Creating object of class
input = input("Enter a number or word to check if it is Palindrome or not:")
result = sol.isPalindrome(input)
if(result):
    print("The given input is Palindrome", input)
else:
    print("The given input is not Palindrome", input)
