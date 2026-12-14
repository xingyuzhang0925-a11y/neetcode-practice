# Koko Eating Bananas

**Medium · Binary Search** · [NeetCode 题目链接](https://neetcode.io/problems/eating-bananas) · 代码文件：[`koko_eating_bananas.py`](koko_eating_bananas.py)

---

## 一句话题意 / Problem in one line

有几堆香蕉，要在 h 小时内吃完。每小时只能吃**一堆**里的 k 根（这堆不够 k 根就吃完这堆，这一小时也就结束了）。求**最慢**的速度 k。

*Find the smallest eating speed `k` that lets Koko finish all the piles within `h` hours.*

例子：`piles = [1, 4, 3, 2]`，`h = 9` → 答案 `2`
- 速度 2：1 根那堆要 1 小时，4 根要 2 小时，3 根要 2 小时，2 根要 1 小时 → 一共 **6 小时** ≤ 9 ✅
- 速度 1：1 + 4 + 3 + 2 = **10 小时** > 9 ❌
- 所以最慢的速度是 2

## 我第一反应 / 卡在哪 / Where I got stuck

- （复习时自己填）

## 关键思路 / Key idea

**这题不是在数组里二分，而是在"答案可能的范围"里二分。**

- 速度最慢是 **1**，最快只要 **max(piles)** 就够了（再快也是每堆 1 小时）
- 速度越快，用的时间越少，这个关系是单调的
- 所以在 1 ~ max(piles) 之间**猜一个速度**：
  - 来得及 → 记下来，再试试**更慢**的（往左找）
  - 来不及 → 只能**更快**（往右找）

*Binary search on the speed, from 1 to max(piles). If a speed is fast enough, record it and try slower; if not, try faster.*

**一堆香蕉要几小时？**`math.ceil(p / k)`，就是 p ÷ k 再**向上取整**，不满一小时也算一小时。
比如 3 根、速度 2：3 ÷ 2 = 1.5 → 要 **2** 小时。

## 每种写法一句话 / Each approach in one sentence

| 写法 | 中文 | English |
|---|---|---|
| 1 暴力 | 从速度 1 开始一个个试，第一个能在 h 小时内吃完的就是答案 | *Try every speed starting from 1, and return the first one that finishes within h hours.* |
| 2 二分 ✅ | 在 1 到最大堆之间二分速度，来得及就记下来再试更慢的，来不及就试更快的 | *Binary search the speed between 1 and the largest pile. If it's fast enough, save it and try slower; otherwise try faster.* |

---

## 速度和时间的关系（为什么能二分）

`piles = [1, 4, 3, 2]`

| 速度 k | 每堆要几小时 | 一共 | h = 9 来得及吗？ |
|---|---|---|---|
| 1 | 1, 4, 3, 2 | 10 | ❌ |
| **2** | 1, 2, 2, 1 | 6 | ✅ ← 第一个来得及的 |
| 3 | 1, 2, 1, 1 | 5 | ✅ |
| 4 | 1, 1, 1, 1 | 4 | ✅ |

最右一列是 ❌❌…❌✅✅…✅，**前面全是不行，后面全是行**。要找的就是**第一个 ✅**，这正好是二分查找最擅长的。
（是不是很像 Binary Search 里的"下界"？找第一个满足条件的位置。）

---

## 写法 1：暴力 Brute force

```python
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        k = 1
        while True:
            total = 0
            for p in piles:
                total += math.ceil(p / k)
            if total <= h:
                return k
            k += 1
```

从 1 开始一个个试，最坏要试到 max(piles)。每试一个速度都要把所有堆算一遍。

---

## 写法 2：二分查找 Binary search ✅ 面试主答案

```python
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left, right = 1, max(piles)
        res = right
        while left <= right:
            k = (left + right) // 2
            total = 0
            for p in piles:
                total += math.ceil(p / k)
            if total <= h:
                res = k
                right = k - 1
            else:
                left = k + 1
        return res
```

**和 Binary Search 那题对比：**

| | Binary Search | Koko |
|---|---|---|
| 在什么里面找 | 数组的下标 | 速度 1 ~ max(piles) |
| 中间值怎么判断 | `nums[mid]` 和 target 比 | 算速度 k 要几小时，和 h 比 |
| 找到合适的之后 | 直接返回 | **先记到 res，继续往左找更慢的** |

**为什么要 `res`？**普通二分找到就返回。这题找到一个"来得及"的速度后，还不知道有没有**更慢**也来得及的，所以先记下来，继续往左找。循环结束时，res 里就是最慢的那个。

**为什么一开始 `res = right`？**max(piles) 一定来得及（每堆 1 小时，题目保证 h ≥ 堆数），所以先用它当保底答案。

**走一遍：`piles = [1, 4, 3, 2]`，`h = 9`**

| 轮 | left | right | 试 k | 要几小时 | ≤ 9？ | 做什么 | res |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 4 | 2 | 1+2+2+1 = 6 | ✅ | 记下 2，试更慢：right = 1 | 2 |
| 2 | 1 | 1 | 1 | 1+4+3+2 = 10 | ❌ | 要更快：left = 2 | 2 |
| 3 | left = 2 > right = 1，结束 | | | | | 返回 **2** | |

---

## 复杂度 / Complexity

n = 堆数，m = 最大那堆的香蕉数 max(piles)

| 写法 Approach | 时间 Time | 空间 Space | 为什么 |
|---|---|---|---|
| 1 暴力 | O(n · m) | O(1) | 最多试 m 个速度，每个速度算 n 堆 |
| **2 二分** | **O(n · log m)** | **O(1)** | 二分 m 个速度要 log m 次，每次算 n 堆 |

假设 m = 10 亿：暴力最多试 10 亿个速度，二分只要大约 30 次。

---

## 英文讲解 / How I explain it in the interview

> The answer must be between **1** and the **largest pile**, because eating faster than the largest pile doesn't save any time. And the faster Koko eats, the fewer hours she needs, so I can **binary search on the speed**. For each speed k, I add up the hours for every pile, rounding up with ceiling. If the total is within h, k works, so I save it and try a **slower** speed. If not, I try a **faster** one. This is **O(n log m)** time, where m is the largest pile, and **O(1)** space.

## 本题词汇 / Key words

| 英文 | 中文 |
|---|---|
| pile | 一堆 |
| eating rate / speed | 吃的速度 |
| minimum | 最小值 |
| within h hours | 在 h 小时之内 |
| round up / ceiling | 向上取整（`math.ceil`） |
| binary search on the answer | 对答案二分 |
| monotonic | 单调的（一直增加或一直减少） |
| fast enough | 够快、来得及 |

## 容易错的地方 / Common mistakes

- 时间要**向上取整**：写成 `p // k` 会少算，3 根速度 2 会算成 1 小时，其实要 2 小时。
- `right` 是 `max(piles)`，不是 `len(piles)`。二分的是速度，不是下标。
- 找到来得及的速度**不能直接返回**，要记到 res 里继续往左找更慢的。
- 忘了 `import math`（NeetCode 上已经自动导入，自己电脑上跑要写）。
