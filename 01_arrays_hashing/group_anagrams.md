# Group Anagrams

**Medium · Arrays & Hashing** · [NeetCode 题目链接](https://neetcode.io/problems/anagram-groups) · 代码文件：[`group_anagrams.py`](group_anagrams.py)

> 前置题：[Valid Anagram](valid_anagram.md)，判断**两个**词是不是 anagram。这题是把**一堆**词分组。

---

## 一句话题意 / Problem in one line

给一堆单词，把互为 anagram（字母一样、顺序不同）的放进同一组。组的顺序随意。

*Group the strings that are anagrams of each other. The groups can be in any order.*

例子：`["act", "pots", "tops", "cat", "stop", "hat"]`
→ `[["hat"], ["act", "cat"], ["stop", "pots", "tops"]]`

## 我第一反应 / 卡在哪 / Where I got stuck

- （复习时自己填）

## 关键思路 / Key idea

**给每个单词做一把"钥匙"：anagram 的钥匙一模一样，不是 anagram 的钥匙不一样。**
用一个哈希表，**钥匙 → 这一组的单词**。每个单词算出钥匙，放进对应的组里。

*Give each word a key so that anagrams share the same key. Use a hash map from key to the list of words, and put each word into its group.*

钥匙怎么做？两种办法，就是两种写法：
1. **把字母排好序**：`"tops"`、`"pots"`、`"stop"` 排完都是 `"opst"`
2. **数每个字母几个**：`"act"` 和 `"cat"` 都是 a×1、c×1、t×1

## 每种写法一句话 / Each approach in one sentence

| 写法 | 中文 | English |
|---|---|---|
| 1 排序 | 把每个单词的字母排好序当钥匙，钥匙一样的放进同一组 | *Sort the letters of each word and use that as the key. Words with the same key go in the same group.* |
| 2 数字母 ✅ | 用 26 格数组数每个字母出现几次，变成 tuple 当钥匙，钥匙一样的放进同一组 | *Count each letter with an array of 26, turn it into a tuple, and use that as the key.* |

---

## 这题的四个新工具

| 写法 | 作用 | 例子 |
|---|---|---|
| `defaultdict(list)` | 一种特殊的 dict：查一个**还不存在的钥匙**时，自动给它一个空列表，不会报错 | `res["opst"].append("tops")` 第一次也能直接用 |
| `"".join(列表)` | 把一个字母列表**拼回字符串** | `"".join(['o','p','s','t'])` → `"opst"` |
| `tuple(列表)` | 把列表变成 tuple（元组）。tuple 和列表很像，但**不能改**，所以**能当 dict 的钥匙** | `tuple([1, 0, 2])` → `(1, 0, 2)` |
| `res.values()` | 取出 dict 里**所有的值**（不要钥匙） | 外面再套 `list(...)` 变成列表 |

**为什么要 defaultdict？**普通 dict 写 `res[key].append(s)`，如果 key 还不存在会报 KeyError。以前我们用 `.get(key, 0)` 解决，这里用 defaultdict 更省事。

**为什么列表不能当钥匙？**dict 的钥匙必须是**不能改的东西**（字符串、数字、tuple 都行）。列表可以改，万一改了，就找不到原来那一行了，所以 Python 不允许。

---

## 写法 1：排序当钥匙 Sorting

```python
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)
        for s in strs:
            key = "".join(sorted(s))
            res[key].append(s)
        return list(res.values())
```

**走一遍：`["act", "pots", "tops", "cat", "stop", "hat"]`**

| 单词 | sorted 后 | 钥匙 | res |
|---|---|---|---|
| act | a c t | `"act"` | `{"act": ["act"]}` |
| pots | o p s t | `"opst"` | `{"act": ["act"], "opst": ["pots"]}` |
| tops | o p s t | `"opst"` | `{..., "opst": ["pots", "tops"]}` |
| cat | a c t | `"act"` | `{"act": ["act", "cat"], ...}` |
| stop | o p s t | `"opst"` | `{..., "opst": ["pots", "tops", "stop"]}` |
| hat | a h t | `"aht"` | `{..., "aht": ["hat"]}` |

最后 `res.values()` → `[["act", "cat"], ["pots", "tops", "stop"], ["hat"]]`

---

## 写法 2：数字母当钥匙 Hash table ✅ 面试主答案

```python
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)
        for s in strs:
            count = [0] * 26
            for c in s:
                count[ord(c) - ord('a')] += 1
            res[tuple(count)].append(s)
        return list(res.values())
```

数字母的部分和 **Valid Anagram 的 26 格数组**一模一样。不同的是：那题数完是拿来比，这题数完是拿来**当钥匙**。

`"cat"` 和 `"act"` 的 count 都是：a 格 = 1，c 格 = 1，t 格 = 1，其余都是 0 → 钥匙一样 → 同一组。

---

## 复杂度 / Complexity

m = 单词个数，n = 最长单词的长度

| 写法 Approach | 时间 Time | 空间 Space | 为什么 |
|---|---|---|---|
| 1 排序 | O(m · n log n) | O(m · n) | 每个单词排序要 n log n，一共 m 个 |
| **2 数字母** | **O(m · n)** | **O(m)** 额外 + O(m · n) 输出 | 每个单词数一遍字母要 n，一共 m 个；钥匙固定 26 格 |

写法 2 去掉了排序的 log n，所以更快。

---

## 英文讲解 / How I explain it in the interview

> Anagrams have the same letters, so I give each word a **key** that's the same for all its anagrams. I count how many times each letter appears using an **array of 26**, and turn it into a **tuple** so it can be used as a dictionary key. Then I use a **hash map** from that key to a list of words, and add each word to its group. At the end, I return all the lists in the map. If there are m words with length up to n, this is **O(m · n)** time. Another way is to use the sorted word as the key, but that's O(m · n log n) because of the sorting.

## 本题词汇 / Key words

| 英文 | 中文 |
|---|---|
| group (动词) | 分组 |
| sublist | 子列表 |
| key | 钥匙、键 |
| tuple | 元组（不能改的列表） |
| immutable | 不可改变的 |
| default dictionary | 带默认值的字典 |

## 容易错的地方 / Common mistakes

- 直接用列表 `count` 当钥匙，会报错 `TypeError: unhashable type: 'list'`，要写 `tuple(count)`。
- `sorted(s)` 返回的是**列表**，也不能当钥匙，要用 `"".join(...)` 拼回字符串（或者 `tuple(sorted(s))`）。
- 最后返回 `res.values()` 要套上 `list(...)`。
- 用普通 `{}` 而不是 `defaultdict(list)`，第一次 append 会报 KeyError。
