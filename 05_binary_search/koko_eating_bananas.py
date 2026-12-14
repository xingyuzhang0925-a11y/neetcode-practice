"""
Koko Eating Bananas (Medium · Binary Search)
笔记见 koko_eating_bananas.md / Notes: koko_eating_bananas.md
"""

import math
from typing import List


# ---------- 写法 1：暴力 Brute force · O(n·m) time, O(1) space ----------
class SolutionBruteForce:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        k = 1
        while True:                             # 从速度 1 开始一个个试
            total = 0
            for p in piles:
                total += math.ceil(p / k)
            if total <= h:
                return k                        # 第一个来得及的就是最慢的
            k += 1


# ---------- 写法 2：二分查找 Binary search · O(n·log m) time, O(1) space ✅ ----------
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left, right = 1, max(piles)             # 速度最慢 1，最快 max(piles) 就够了
        res = right
        while left <= right:
            k = (left + right) // 2             # 试中间这个速度
            total = 0
            for p in piles:
                total += math.ceil(p / k)       # 一堆要几小时，不满一小时也算一小时
            if total <= h:                      # 来得及
                res = k                         # 先记下来
                right = k - 1                   # 再试试更慢的
            else:                               # 来不及
                left = k + 1                    # 只能吃快点
        return res


# ---------- 自己测一下 / Quick tests ----------
if __name__ == "__main__":
    for cls in [SolutionBruteForce, Solution]:
        sol = cls()
        assert sol.minEatingSpeed([1, 4, 3, 2], 9) == 2
        assert sol.minEatingSpeed([25, 10, 23, 4], 4) == 25
        assert sol.minEatingSpeed([3, 6, 7, 11], 8) == 4
        assert sol.minEatingSpeed([30, 11, 23, 4, 20], 5) == 30
        assert sol.minEatingSpeed([30, 11, 23, 4, 20], 6) == 23
    print("All tests passed ✅")
