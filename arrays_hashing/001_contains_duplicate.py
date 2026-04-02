"""
Problem: Contains Duplicate
LeetCode: #217
Difficulty: Easy
Topic: Arrays & Hashing
Attempts: 2
Last Practiced: 2026-04-02
---
Approach: Hash Set — store seen elements, O(1) lookup
Time: O(n) | Space: O(n)
"""

from typing import List


# ======================================================
# Attempt 1 — 2026-04-02
# Approach: Brute force — check every pair
# Time: O(n²) | Space: O(1)
# ======================================================

# class Solution:
#     def containsDuplicate(self, nums: List[int]) -> bool:
#         for i in range(len(nums)):
#             for j in range(i+1, len(nums)):
#                 if nums[i] == nums[j]:
#                     return True
#         return False


# ======================================================
# Attempt 2 — 2026-04-02
# Approach: Hash Set — O(1) lookup, one pass
# Time: O(n) | Space: O(n)
# ======================================================

class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        seen = set()
        for num in nums:
            if num in seen:
                return True
            seen.add(num)
        return False


# ======================================================
# TEST CASES
# ======================================================

if __name__ == "__main__":
    sol = Solution()

    assert sol.containsDuplicate([1, 2, 3, 1]) == True
    assert sol.containsDuplicate([1, 2, 3, 4]) == False
    assert sol.containsDuplicate([1, 1, 1, 3]) == True
    assert sol.containsDuplicate([]) == False
    assert sol.containsDuplicate([1]) == False

    print("All tests passed!")