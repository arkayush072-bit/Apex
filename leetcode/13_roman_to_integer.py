# Problem: 13. Roman to Integer
# Difficulty: Easy
# Domain: Machine Learning / AI (Tag: Math)
# Link: https://leetcode.com/problems/roman-to-integer/
#
# Complexity Analysis:
# - Time Complexity: O(n), where n is the length of s, iterating once through the string.
# - Space Complexity: O(1), using a fixed-size mapping of 7 Roman numeral symbols.


class Solution:
    _VALUES = {
        "I": 1,
        "V": 5,
        "X": 10,
        "L": 50,
        "C": 100,
        "D": 500,
        "M": 1000,
    }

    def romanToInt(self, s: str) -> int:
        """Convert a valid Roman numeral string s in [1, 3999] to an integer."""
        total = 0
        n = len(s)
        for i, ch in enumerate(s):
            val = self._VALUES[ch]
            if i + 1 < n and val < self._VALUES[s[i + 1]]:
                total -= val
            else:
                total += val
        return total
