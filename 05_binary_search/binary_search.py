"""
Binary Search (Easy · Binary Search)
笔记见 binary_search.md / Notes: binary_search.md
"""

import bisect
from typing import List


# ---------- 写法 1：循环 Iterative · O(log n) time, O(1) space ✅（我自己写的） ----------
class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left, right = 0, len(nums) - 1
        while left <= right:                    # 范围里还有数就继续找
            mid = (left + right) // 2           # 取中间
            if nums[mid] == target:
                return mid                      # 找到了
            elif nums[mid] < target:
                left = mid + 1                  # 中间太小 → 去右半边找
            else:
                right = mid - 1                 # 中间太大 → 去左半边找
        return -1                               # 范围空了还没找到


# ---------- 写法 2：递归 Recursive · O(log n) time, O(log n) space ----------
class SolutionRecursive:
    def search(self, nums: List[int], target: int) -> int:
        def helper(left: int, right: int) -> int:
            if left > right:                    # 范围空了
                return -1
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid
            if nums[mid] < target:
                return helper(mid + 1, right)   # 去右半边
            return helper(left, mid - 1)        # 去左半边
        return helper(0, len(nums) - 1)


# ---------- 写法 3：Python 自带 Built-in bisect · O(log n) time, O(1) space ----------
class SolutionBuiltIn:
    def search(self, nums: List[int], target: int) -> int:
        i = bisect.bisect_left(nums, target)    # target 应该插在哪
        if i < len(nums) and nums[i] == target:
            return i
        return -1


# ---------- 自己测一下 / Quick tests ----------
if __name__ == "__main__":
    for cls in [Solution, SolutionRecursive, SolutionBuiltIn]:
        sol = cls()
        assert sol.search([-1, 0, 2, 4, 6, 8], 4) == 3
        assert sol.search([-1, 0, 2, 4, 6, 8], 3) == -1
        assert sol.search([5], 5) == 0
        assert sol.search([5], 1) == -1
        assert sol.search([1, 3], 3) == 1
        assert sol.search([1, 3], 9) == -1
    print("All tests passed ✅")
