# Problem: 26. Remove Duplicates from Sorted Array
# Difficulty: Easy
# Domain: Data Science (Tag: Two Pointers)
# Link: https://leetcode.com/problems/remove-duplicates-from-sorted-array/
#
# Complexity Analysis:
# - Time Complexity: O(n), where n is the length of nums, via a single two-pointer pass.
# - Space Complexity: O(1), modifying the input list in-place.

from typing import List


class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        """Remove duplicates from sorted nums in-place and return the count of unique elements."""
        if not nums:
            return 0

        write = 1
        for read in range(1, len(nums)):
            if nums[read] != nums[write - 1]:
                nums[write] = nums[read]
                write += 1

        return write
