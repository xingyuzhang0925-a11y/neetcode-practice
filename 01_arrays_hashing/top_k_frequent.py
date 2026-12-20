"""
Top K Frequent Elements (Medium · Arrays & Hashing)
笔记见 top_k_frequent.md / Notes: top_k_frequent.md
"""

import heapq
from typing import List


# ---------- 写法 1：排序 Sorting · O(n log n) time, O(n) space ----------
class SolutionSorting:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        for num in nums:
            count[num] = count.get(num, 0) + 1          # 数每个数出现几次

        arr = []
        for num, cnt in count.items():
            arr.append([cnt, num])                      # [次数, 数字]
        arr.sort()                                      # 按次数从小到大

        res = []
        while len(res) < k:
            res.append(arr.pop()[1])                    # 从最后（次数最多）拿
        return res


# ---------- 写法 2：小顶堆 Min-heap · O(n log k) time, O(n + k) space ----------
class SolutionHeap:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        for num in nums:
            count[num] = count.get(num, 0) + 1

        heap = []
        for num in count.keys():
            heapq.heappush(heap, (count[num], num))     # 放进堆
            if len(heap) > k:
                heapq.heappop(heap)                     # 超过 k 个，踢掉次数最少的

        res = []
        for _ in range(k):
            res.append(heapq.heappop(heap)[1])
        return res


# ---------- 写法 3：桶排序 Bucket sort · O(n) time, O(n) space ✅ ----------
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        freq = [[] for _ in range(len(nums) + 1)]      # 第 i 个桶放"出现 i 次的数"

        for num in nums:
            count[num] = count.get(num, 0) + 1
        for num, cnt in count.items():
            freq[cnt].append(num)                       # 按次数放进桶

        res = []
        for i in range(len(freq) - 1, 0, -1):           # 从次数最多的桶往下拿
            for num in freq[i]:
                res.append(num)
                if len(res) == k:
                    return res
        return res


# ---------- 自己测一下 / Quick tests ----------
if __name__ == "__main__":
    for cls in [SolutionSorting, SolutionHeap, Solution]:
        sol = cls()
        assert sorted(sol.topKFrequent([1, 2, 2, 3, 3, 3], 2)) == [2, 3]
        assert sol.topKFrequent([7, 7], 1) == [7]
        assert sorted(sol.topKFrequent([1, 1, 1, 2, 2, 3], 2)) == [1, 2]
        assert sol.topKFrequent([5], 1) == [5]
    print("All tests passed ✅")
