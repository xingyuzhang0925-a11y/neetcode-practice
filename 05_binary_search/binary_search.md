# Binary Search

**Easy · Binary Search** · [NeetCode 题目链接](https://neetcode.io/problems/binary-search) · 代码文件：[`binary_search.py`](binary_search.py)

---

## 一句话题意 / Problem in one line

在一个**从小到大排好序**、没有重复的数组里找 target，找到返回下标，找不到返回 `-1`。**要求时间 O(log n)**。

*Find `target` in a sorted array and return its index, or `-1` if it isn't there. It must run in O(log n) time.*

## 我第一反应 / 卡在哪 / Where I got stuck

- 2026-12-09：**自己独立写出来了**，第一次提交就通过 ✅

## 关键思路 / Key idea

**猜数字游戏：**每次都猜中间那个。猜大了，答案一定在左半边；猜小了，一定在右半边。每猜一次，范围就**砍掉一半**。

*Always check the middle. If it's too small, the target must be in the right half; if it's too big, it must be in the left half. Each step cuts the search range in half.*

能这样做的前提：**数组是排好序的**。

## 每种写法一句话 / Each approach in one sentence

| 写法 | 中文 | English |
|---|---|---|
| 1 循环 ✅ | 左右两个边界，每次看中间，太小就把左边界移到中间右边，太大就把右边界移到中间左边，直到找到或范围为空 | *Keep left and right boundaries. Check the middle each time. If it's too small, move left to mid + 1; if it's too big, move right to mid − 1. Stop when found or when the range is empty.* |
| 2 递归 | 同样的思路，但每次把"剩下的一半"交给函数自己再查一遍 | *Same idea, but the function calls itself on the half that's left.* |
| 3 Python 自带 | 用 `bisect_left` 找到 target 应该在的位置，再检查那里是不是 target | *Use `bisect_left` to find where target would go, then check if it's actually there.* |
| 4 下界 | 找第一个 ≥ target 的位置，再检查它是不是 target | *Find the first position whose value is greater than or equal to the target, then check if it's the target.* |
| 5 上界 | 找第一个 > target 的位置，它左边那个就是最后一个 ≤ target 的，再检查是不是 target | *Find the first position whose value is greater than the target; the one just before it is the last value ≤ target, so check that.* |

---

## 写法 1：循环 Iterative ✅ 面试主答案（我自己写的）

```python
class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left, right = 0, len(nums) - 1
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        return -1
```

**走一遍：`nums = [-1, 0, 2, 4, 6, 8]`，`target = 4`**

| 轮 | left | right | mid | nums[mid] | 和 4 比 | 下一步 |
|---|---|---|---|---|---|---|
| 1 | 0 | 5 | 2 | 2 | 太小 | 去右边：left = 3 |
| 2 | 3 | 5 | 4 | 6 | 太大 | 去左边：right = 3 |
| 3 | 3 | 3 | 3 | 4 | 找到！ | 返回 **3** |

**找不到的情况：`target = 3`**

| 轮 | left | right | mid | nums[mid] | 和 3 比 | 下一步 |
|---|---|---|---|---|---|---|
| 1 | 0 | 5 | 2 | 2 | 太小 | left = 3 |
| 2 | 3 | 5 | 4 | 6 | 太大 | right = 3 |
| 3 | 3 | 3 | 3 | 4 | 太大 | right = 2 |
| 4 | left=3 > right=2，范围空了 | | | | | 返回 **-1** |

### 三个关键细节（最容易写错）

**1. 为什么是 `while left <= right`，不是 `<`？**
`left == right` 时，范围里**还剩一个数**，也要检查。写成 `<` 的话，`nums = [5], target = 5` 会直接跳过，返回 -1，错了。

**2. 为什么是 `mid + 1` 和 `mid - 1`，不是 `mid`？**
mid 已经检查过了，不是答案，下次就不用再看它。如果写成 `left = mid`，当 left 和 right 挨着时，mid 会一直算出同一个值，**死循环**。

**3. `//` 是什么？**
整除，结果只保留整数部分：`5 // 2` → `2`。下标必须是整数，所以不能用 `/`（`5 / 2` → `2.5`）。

---

## 写法 2：递归 Recursive

```python
class Solution:
    def search(self, nums: List[int], target: int) -> int:
        def helper(left, right):
            if left > right:
                return -1
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid
            if nums[mid] < target:
                return helper(mid + 1, right)
            return helper(left, mid - 1)
        return helper(0, len(nums) - 1)
```

**递归（recursion）**：函数在里面调用自己。这里就是"在剩下的那一半里，用同样的方法再找一次"。

空间是 **O(log n)**：每调用一次自己，电脑要记住一层"还没做完的事"，一共大约 log n 层。所以循环写法（O(1)）更省空间，面试写循环就行。

---

## 写法 3：Python 自带 bisect

```python
import bisect

class Solution:
    def search(self, nums: List[int], target: int) -> int:
        i = bisect.bisect_left(nums, target)
        if i < len(nums) and nums[i] == target:
            return i
        return -1
```

`bisect_left(nums, target)` 返回"target 如果要插进去，应该放在第几位"。它自己内部就是二分查找。
面试时**不要只写这个**，面试官就是想看你自己写二分。可以最后补一句"Python 也有内置的 bisect 模块"。

---

## 写法 4：下界 Lower Bound

**找的是：第一个 ≥ target 的数在哪。**找到以后，再检查那个位置是不是 target。

```python
class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left, right = 0, len(nums)          # right 是 len，不减 1
        while left < right:                 # 没有等号
            mid = left + (right - left) // 2
            if nums[mid] >= target:
                right = mid                 # mid 可能就是答案，留着
            else:
                left = mid + 1              # mid 太小，扔掉
        if left < len(nums) and nums[left] == target:
            return left
        return -1
```

**走一遍：`nums = [-1, 0, 2, 4, 6, 8]`，`target = 4`**

| 轮 | left | right | mid | nums[mid] | ≥ 4 吗？ | 下一步 |
|---|---|---|---|---|---|---|
| 1 | 0 | 6 | 3 | 4 | ✅ | right = 3 |
| 2 | 0 | 3 | 1 | 0 | ❌ | left = 2 |
| 3 | 2 | 3 | 2 | 2 | ❌ | left = 3 |
| 4 | left = right = 3，停 | | | | | nums[3] = 4 ✅，返回 **3** |

## 写法 5：上界 Upper Bound

**找的是：第一个 > target 的数在哪。**它左边那一个，就是最后一个 ≤ target 的数，再检查它是不是 target。

```python
class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left, right = 0, len(nums)
        while left < right:
            mid = left + (right - left) // 2
            if nums[mid] > target:
                right = mid                 # mid 可能就是"第一个大于"，留着
            else:
                left = mid + 1              # mid ≤ target，扔掉
        if left > 0 and nums[left - 1] == target:
            return left - 1
        return -1
```

**走一遍：`nums = [-1, 0, 2, 4, 6, 8]`，`target = 4`**

| 轮 | left | right | mid | nums[mid] | > 4 吗？ | 下一步 |
|---|---|---|---|---|---|---|
| 1 | 0 | 6 | 3 | 4 | ❌ | left = 4 |
| 2 | 4 | 6 | 5 | 8 | ✅ | right = 5 |
| 3 | 4 | 5 | 4 | 6 | ✅ | right = 4 |
| 4 | left = right = 4，停 | | | | | 看左边一个 nums[3] = 4 ✅，返回 **3** |

### 下界和上界的区别（有重复数字时才看得出来）

`nums = [1, 3, 3, 3, 5]`，`target = 3`

| | 找的是 | 停在 | 返回 |
|---|---|---|---|
| 下界 | 第一个 ≥ 3 | 下标 1（第一个 3） | **1**：3 第一次出现的位置 |
| 上界 | 第一个 > 3 | 下标 4（那个 5） | 4 − 1 = **3**：3 最后一次出现的位置 |

### 普通二分 vs 下界 / 上界：两套规则别混

| | 普通二分（写法 1） | 下界 / 上界（写法 4、5） |
|---|---|---|
| right 一开始 | `len(nums) - 1` | `len(nums)` |
| while 条件 | `left <= right`（有等号） | `left < right`（没等号） |
| 缩小右边 | `right = mid - 1` | `right = mid` |
| 什么时候停 | 找到就停 | 一直缩到 left = right |
| 最后 | 没找到返回 -1 | 要检查停的位置是不是 target |

**为什么下界 / 上界里是 `right = mid`，不减 1？**
因为 mid 可能就是要找的那个"第一个"，不能扔掉。普通二分里 mid 已经确定不是答案了，所以可以扔掉。

**`mid = left + (right - left) // 2` 是什么？**
和 `(left + right) // 2` 结果一样。Java、C++ 里 left + right 太大会溢出，所以这样写。Python 不会溢出，两种都行。

---

## 复杂度 / Complexity

| 写法 Approach | 时间 Time | 空间 Space | 为什么 |
|---|---|---|---|
| **1 循环** | **O(log n)** | **O(1)** | 每次砍一半；只用了 left、right、mid |
| 2 递归 | O(log n) | O(log n) | 每次砍一半；递归要记住 log n 层 |
| 3 bisect | O(log n) | O(1) | 内部就是二分 |
| 4 下界 | O(log n) | O(1) | 每次砍一半 |
| 5 上界 | O(log n) | O(1) | 每次砍一半 |

### 为什么是 O(log n)？

每查一次，范围**砍掉一半**。n 个数要砍几次才剩 1 个？

| n | 砍的过程 | 次数 |
|---|---|---|
| 8 | 8 → 4 → 2 → 1 | 3 |
| 1024 | 1024 → 512 → … → 1 | 10 |
| 100 万 | | 约 20 |

"2 要乘自己几次才等于 n"，就是 **log₂ n**。100 万个数，从头一个个找最多要 100 万次，二分最多只要 20 次。

---

## 英文讲解 / How I explain it in the interview

> Since the array is **sorted**, I can use **binary search**. I keep two pointers, left and right, for the range I'm searching. Each time, I check the **middle** element. If it equals the target, I return its index. If it's smaller than the target, the target must be in the right half, so I move left to mid + 1. If it's bigger, I move right to mid − 1. If left goes past right, the target isn't there, so I return −1. Each step **halves** the search range, so it's **O(log n) time** and **O(1) space**.

## 本题词汇 / Key words

| 英文 | 中文 |
|---|---|
| binary search | 二分查找 |
| sorted in ascending order | 按升序（从小到大）排好 |
| distinct | 互不相同的 |
| middle / mid | 中间 |
| halve / cut in half | 砍掉一半 |
| search range | 查找范围 |
| integer division | 整除（`//`） |
| recursion / recursive | 递归 |
| lower bound / upper bound | 下界 / 上界 |
| overflow | 溢出 |
| logarithmic | 对数级的 |

## 容易错的地方 / Common mistakes

- `while left < right` 少了等号，只剩一个数时会漏查。
- 写成 `left = mid` / `right = mid`，可能死循环。
- 用了 `/` 而不是 `//`，下标变成小数会报错。
- 忘了最后的 `return -1`。
