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


# ---------- 写法 4：下界 Lower Bound · O(log n) time, O(1) space ----------
# 找"第一个 >= target 的数"的位置，再看它是不是 target
class SolutionLowerBound:
    def search(self, nums: List[int], target: int) -> int:
        left, right = 0, len(nums)              # 注意：right 是 len，不减 1
        while left < right:                     # 注意：没有等号
            mid = left + (right - left) // 2
            if nums[mid] >= target:
                right = mid                     # mid 可能就是答案，留着
            else:
                left = mid + 1                  # mid 太小，不要了
        if left < len(nums) and nums[left] == target:
            return left
        return -1


# ---------- 写法 5：上界 Upper Bound · O(log n) time, O(1) space ----------
# 找"第一个 > target 的数"的位置，它左边那个就是最后一个 <= target 的数
class SolutionUpperBound:
    def search(self, nums: List[int], target: int) -> int:
        left, right = 0, len(nums)
        while left < right:
            mid = left + (right - left) // 2
            if nums[mid] > target:
                right = mid                     # mid 可能就是"第一个大于"，留着
            else:
                left = mid + 1                  # mid <= target，不要了
        if left > 0 and nums[left - 1] == target:
            return left - 1
        return -1


# ---------- 自己测一下 / Quick tests ----------
if __name__ == "__main__":
    for cls in [Solution, SolutionRecursive, SolutionBuiltIn,
                SolutionLowerBound, SolutionUpperBound]:
        sol = cls()
        assert sol.search([-1, 0, 2, 4, 6, 8], 4) == 3
        assert sol.search([-1, 0, 2, 4, 6, 8], 3) == -1
        assert sol.search([5], 5) == 0
        assert sol.search([5], 1) == -1
        assert sol.search([1, 3], 3) == 1
        assert sol.search([1, 3], 9) == -1
        assert sol.search([1, 3], 0) == -1
    # 有重复时：下界找第一个，上界找最后一个
    assert SolutionLowerBound().search([1, 3, 3, 3, 5], 3) == 1
    assert SolutionUpperBound().search([1, 3, 3, 3, 5], 3) == 3
    print("All tests passed ✅")
