# Problem: 14. Longest Common Prefix
# Difficulty: Easy
# Domain: Cybersecurity (Tag: Trie)
# Link: https://leetcode.com/problems/longest-common-prefix/
#
# Complexity Analysis:
# - Time Complexity: O(S), where S is the sum of all characters in strs (stops early on first mismatch).
# - Space Complexity: O(1) auxiliary space, excluding the returned prefix string.

from typing import List


class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        """Return the longest common prefix shared by all strings in strs."""
        if not strs:
            return ""

        first = strs[0]
        for i, ch in enumerate(first):
            for s in strs[1:]:
                if i >= len(s) or s[i] != ch:
                    return first[:i]

        return first
