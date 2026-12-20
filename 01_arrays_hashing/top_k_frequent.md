# Top K Frequent Elements

**Medium · Arrays & Hashing** · [NeetCode 题目链接](https://neetcode.io/problems/top-k-elements-in-list) · 代码文件：[`top_k_frequent.py`](top_k_frequent.py)

---

## 一句话题意 / Problem in one line

找出数组里**出现次数最多的 k 个数**，顺序随意。

*Return the k numbers that appear most often. The order doesn't matter.*

例子：`nums = [1, 2, 2, 3, 3, 3]`，`k = 2`
- 1 出现 1 次，2 出现 2 次，3 出现 3 次
- 最多的两个是 3 和 2 → `[2, 3]`

## 我第一反应 / 卡在哪 / Where I got stuck

- （复习时自己填）

## 关键思路 / Key idea

分两步：
1. **先数**：用哈希表数每个数出现几次（和 Valid Anagram 一样）
2. **再挑**：从次数里挑出最多的 k 个。三种写法就是三种"挑"的办法

*Step 1: count how often each number appears with a hash map. Step 2: pick the k numbers with the highest counts. The three approaches are three ways to do step 2.*

## 每种写法一句话 / Each approach in one sentence

| 写法 | 中文 | English |
|---|---|---|
| 1 排序 | 数完次数后，按次数排序，从最多的那头拿 k 个 | *Count, sort by count, and take the k with the highest counts.* |
| 2 小顶堆 | 数完次数后，放进一个最多装 k 个的堆，超过就踢掉次数最少的，最后堆里剩下的就是答案 | *Count, then keep a min-heap of size k. If it grows bigger than k, remove the smallest count. What's left is the answer.* |
| 3 桶排序 ✅ | 数完次数后，按次数放进桶（第 i 个桶放出现 i 次的数），从最大的桶往下拿 k 个 | *Count, then put each number in a bucket by its count. Go from the biggest bucket down and take k numbers.* |

---

## 第一步（三种写法都一样）：数次数

```python
count = {}
for num in nums:
    count[num] = count.get(num, 0) + 1
```

`nums = [1, 2, 2, 3, 3, 3]` → `count = {1: 1, 2: 2, 3: 3}`

`.items()`：同时拿到字典的**钥匙和值**。`for num, cnt in count.items()` 会依次得到 `(1, 1)`、`(2, 2)`、`(3, 3)`。

---

## 写法 1：排序 Sorting

```python
arr = []
for num, cnt in count.items():
    arr.append([cnt, num])          # 次数放前面，排序时按次数排
arr.sort()                          # [[1, 1], [2, 2], [3, 3]]

res = []
while len(res) < k:
    res.append(arr.pop()[1])        # pop() 拿走最后一个（次数最多），[1] 取数字
return res
```

**为什么 `[cnt, num]` 次数放前面？**排序时先比第一个元素，所以次数在前，就是按次数排。
**`arr.pop()`**：拿走并返回列表的**最后一个**，排完序后最后一个次数最多。

---

## 写法 2：小顶堆 Min-heap

**堆（heap）是什么？**一种特殊的容器，**随时都能一步拿到最小的那个**。Python 用 `heapq`：
- `heapq.heappush(heap, x)`：放进去
- `heapq.heappop(heap)`：拿走**最小的**那个

**思路：**堆里最多只留 k 个。每放进一个，如果超过 k 个，就把**次数最少的**踢掉。最后留下的就是次数最多的 k 个。

```python
heap = []
for num in count.keys():
    heapq.heappush(heap, (count[num], num))   # (次数, 数字)
    if len(heap) > k:
        heapq.heappop(heap)                   # 踢掉次数最少的

res = []
for _ in range(k):
    res.append(heapq.heappop(heap)[1])
return res
```

像一个只有 k 个座位的 VIP 室：新人进来，人满了就把最不重要的请出去。

---

## 写法 3：桶排序 Bucket sort ✅ 面试主答案

**思路：**准备一排桶，**第 i 个桶装"出现了 i 次的数"**。一个数最多出现 n 次（n = 数组长度），所以准备 n + 1 个桶（0 到 n）。然后从最大的桶往下拿，拿够 k 个就停。

```python
count = {}
freq = [[] for _ in range(len(nums) + 1)]

for num in nums:
    count[num] = count.get(num, 0) + 1
for num, cnt in count.items():
    freq[cnt].append(num)

res = []
for i in range(len(freq) - 1, 0, -1):
    for num in freq[i]:
        res.append(num)
        if len(res) == k:
            return res
```

**走一遍：`nums = [1, 2, 2, 3, 3, 3]`，`k = 2`**

`count = {1: 1, 2: 2, 3: 3}`，有 6 个数，所以 7 个桶（0~6）：

| 桶编号（出现几次） | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| 桶里的数 | | 1 | 2 | 3 | | | |

从桶 6 往下：6、5、4 空的 → 桶 3 拿到 **3** → 桶 2 拿到 **2** → 够 2 个了，返回 `[3, 2]` ✅

**三个新写法：**
- `[[] for _ in range(n)]`：做 n 个**各自独立的**空列表。⚠️ 不能写 `[[]] * n`，那样 n 个格子其实是**同一个列表**，往一个里放，全部都会变
- `range(len(freq) - 1, 0, -1)`：**倒着数**，从 len(freq) − 1 数到 1（不包括 0），每次 −1
- `_`：循环变量用不到时，习惯写成 `_`

---

## 复杂度 / Complexity

n = 数组长度

| 写法 Approach | 时间 Time | 空间 Space | 为什么 |
|---|---|---|---|
| 1 排序 | O(n log n) | O(n) | 排序 |
| 2 小顶堆 | O(n log k) | O(n + k) | 每次放进 / 踢出堆要 log k，堆最多 k 个 |
| **3 桶排序** | **O(n)** | **O(n)** | 数一遍、放一遍桶、扫一遍桶，都是 n |

**为什么桶排序不用排序也能做到？**因为次数最大只有 n，次数本身就可以当"桶的编号"，放进去就自然排好了。

---

## 英文讲解 / How I explain it in the interview

> First, I count how often each number appears using a **hash map**. Then I need the k numbers with the highest counts. Sorting by count would be O(n log n). Instead, I use **bucket sort**. A number can appear at most n times, so I make n + 1 buckets, where **bucket i holds the numbers that appear i times**. Then I go through the buckets from the highest count down, and collect numbers until I have k. Every step is linear, so this is **O(n) time** and **O(n) space**.

## 本题词汇 / Key words

| 英文 | 中文 |
|---|---|
| frequent / frequency | 频繁的 / 频率、出现次数 |
| most frequent | 出现最多的 |
| bucket | 桶 |
| bucket sort | 桶排序 |
| heap / min-heap | 堆 / 小顶堆（随时能拿到最小的） |
| unique | 唯一的 |

## 容易错的地方 / Common mistakes

- 桶要 `len(nums) + 1` 个，因为一个数最多出现 n 次，需要编号 n 的桶。
- 用 `[[]] * n` 做桶，所有桶会变成同一个列表。
- 排序写法里 `[cnt, num]` 写反成 `[num, cnt]`，就变成按数字大小排了。
- 倒着循环写成 `range(len(freq), 0, -1)`，第一个下标会越界。
