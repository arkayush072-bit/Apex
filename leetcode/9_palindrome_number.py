# Problem: 9. Palindrome Number
# Difficulty: Easy
# Domain: Machine Learning / AI (Tag: Math)
# Link: https://leetcode.com/problems/palindrome-number/
#
# Complexity Analysis:
# - Time Complexity: O(log10(x)), since we divide x by 10 in each iteration for half of its digits.
# - Space Complexity: O(1), using only constant extra space without string conversion.


class Solution:
    def isPalindrome(self, x: int) -> bool:
        """Return True if integer x reads the same forward and backward."""
        # Negative numbers and non-zero multiples of 10 cannot be palindromes.
        if x < 0 or (x % 10 == 0 and x != 0):
            return False

        reverted = 0
        while x > reverted:
            reverted = reverted * 10 + x % 10
            x //= 10

        # For odd digit counts, drop the middle digit via reverted // 10.
        return x == reverted or x == reverted // 10
