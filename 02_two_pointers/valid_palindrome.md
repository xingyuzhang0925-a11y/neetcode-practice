# Valid Palindrome

**Easy · Two Pointers** · [NeetCode 题目链接](https://neetcode.io/problems/is-palindrome) · 代码文件：[`valid_palindrome.py`](valid_palindrome.py)

---

## 一句话题意 / Problem in one line

**只看字母和数字、不分大小写**，判断一个字符串正着读和倒着读是不是一样。

*Ignoring case and anything that isn't a letter or digit, does the string read the same forwards and backwards?*

例子：`"Was it a car or a cat I saw?"`
→ 去掉空格和问号、全变小写：`wasitacaroracatisaw`
→ 倒过来还是 `wasitacaroracatisaw` → `True`

## 我第一反应 / 卡在哪 / Where I got stuck

- （复习时自己填）

## 关键思路 / Key idea

**回文 = 第一个和最后一个一样，第二个和倒数第二个一样……**
所以用两个手指，一个从最左边、一个从最右边，往中间走，一对一对地比。遇到空格、标点就跳过。

*Use two pointers, one at each end. Skip anything that isn't a letter or digit, compare the two characters (ignoring case), and move both pointers towards the middle.*

## 每种写法一句话 / Each approach in one sentence

| 写法 | 中文 | English |
|---|---|---|
| 1 清洗后翻转 | 先把字母和数字挑出来变小写，拼成新字符串，再和倒过来的自己比 | *Build a new string with only the letters and digits in lowercase, then check if it equals its reverse.* |
| 2 双指针 ✅ | 左右两个手指往中间走，跳过不是字母数字的，一对对比较，对不上就返回 False | *Use two pointers from both ends, skip non-alphanumeric characters, and compare each pair in lowercase. If any pair doesn't match, return false.* |

---

## 这题的三个新工具

| 写法 | 作用 | 例子 |
|---|---|---|
| `c.isalnum()` | 是不是**字母或数字**（alpha + numeric） | `'a'.isalnum()` → True，`'?'.isalnum()` → False，`' '.isalnum()` → False |
| `c.lower()` | 变成**小写** | `'W'.lower()` → `'w'` |
| `s[::-1]` | 把字符串**倒过来** | `"abc"[::-1]` → `"cba"` |

---

## 写法 1：清洗后翻转 Reverse string

**思路：**先"洗干净"：只留字母和数字、全变小写。然后看它和倒过来的自己是不是一样。

```python
class Solution:
    def isPalindrome(self, s: str) -> bool:
        newStr = ""
        for c in s:
            if c.isalnum():
                newStr += c.lower()
        return newStr == newStr[::-1]
```

**走一遍：`s = "Ab, a"`**

| c | 是字母数字吗？ | newStr |
|---|---|---|
| A | ✅ → 变 `a` | `a` |
| b | ✅ | `ab` |
| , | ❌ 跳过 | `ab` |
| （空格） | ❌ 跳过 | `ab` |
| a | ✅ | `aba` |

`"aba"[::-1]` → `"aba"`，一样 → `True`

**复杂度：**时间 O(n)；空间 **O(n)**，因为新建了一个字符串 newStr。

---

## 写法 2：双指针 Two pointers ✅ 面试主答案

**思路：**不新建字符串，直接在原字符串上用两个手指比。

```python
class Solution:
    def isPalindrome(self, s: str) -> bool:
        l, r = 0, len(s) - 1
        while l < r:
            while l < r and not s[l].isalnum():
                l += 1
            while r > l and not s[r].isalnum():
                r -= 1
            if s[l].lower() != s[r].lower():
                return False
            l += 1
            r -= 1
        return True
```

**每一轮做四件事：**
1. 左手指指着的如果不是字母数字，往右跳，直到指到一个字母或数字
2. 右手指同理，往左跳
3. 比较两个手指指的字符（都变小写）：不一样 → 直接返回 False
4. 一样 → 两个手指**都往中间走一步**

两个手指碰到一起（`l < r` 不成立），说明全部比完都对上了 → 返回 True。

**为什么里面的小 while 也要写 `l < r`？**
防止手指跳过头。比如 `s = ".,"`，全是标点，左手指一直往右跳，如果不加 `l < r`，就会跳出字符串的范围，报错。

**走一遍：`s = "Ab, a"`**（下标：A=0, b=1, `,`=2, 空格=3, a=4）

| 轮 | 跳过之后 l 指 | 跳过之后 r 指 | 比较 | 然后 |
|---|---|---|---|---|
| 1 | 0 `A` | 4 `a` | `a` vs `a` ✅ | l=1, r=3 |
| 2 | 1 `b` | r 从 3（空格）跳到 2（逗号），再跳到 1 `b` | 指的是同一个 `b` ✅ | l=2, r=0 |
| 3 | l < r 不成立，结束 | | | 返回 `True` |

**复杂度：**时间 O(n)，每个字符最多被手指走过一次；空间 **O(1)**，只用了 l、r 两个变量，没新建东西。

---

## 复杂度 / Complexity

| 写法 Approach | 时间 Time | 空间 Space | 为什么 |
|---|---|---|---|
| 1 清洗后翻转 | O(n) | O(n) | 走一遍；新建了字符串和它的翻转 |
| **2 双指针** | **O(n)** | **O(1)** | 两个手指合起来最多走 n 步；只用两个变量 |

**为什么面试用双指针？**时间一样，但空间从 O(n) 降到了 O(1)。面试官常常先让你写出写法 1，再问 *"Can you do it with O(1) extra space?"*，这时就该说双指针。

---

## 和 Two Sum 方法 2 的双指针比

| | Two Sum 方法 2 | Valid Palindrome |
|---|---|---|
| 两个手指从哪开始 | 一左一右 | 一左一右 |
| 怎么移动 | 看和太大还是太小，**每次只动一个** | 比完一对，**两个一起**往中间走 |
| 要不要先排序 | 要 | 不用 |

同一个套路，移动规则不一样。NeetCode **Two Pointers** 这一类的题，都是在变化"手指怎么移动"。

---

## 英文讲解 / How I explain it in the interview

> One simple way is to build a cleaned string with only the letters and digits in lowercase, and check if it equals its reverse. That's O(n) time but O(n) extra space. To use **O(1) space**, I use **two pointers**, one at the start and one at the end. I move each pointer past any characters that aren't letters or digits. Then I compare the two characters in lowercase. If they're different, it's not a palindrome. If they match, I move both pointers towards the middle. If the pointers meet without a mismatch, it's a palindrome. This is **O(n) time** and **O(1) space**.

## 本题词汇 / Key words

| 英文 | 中文 |
|---|---|
| palindrome | 回文（正着读倒着读一样） |
| alphanumeric | 字母或数字 |
| non-alphanumeric | 不是字母也不是数字（空格、标点等） |
| case-insensitive / ignoring case | 不分大小写 |
| lowercase / uppercase | 小写 / 大写 |
| reverse | 翻转、倒过来 |
| skip | 跳过 |
| towards the middle | 往中间 |
| mismatch | 对不上 |

## 容易错的地方 / Common mistakes

- 忘了把字母变小写，`'A'` 和 `'a'` 会被当成不一样。
- 里面的小 while 忘了加 `l < r`，遇到全是标点的字符串会越界报错。
- 比完一对忘了 `l += 1` 和 `r -= 1`，程序会一直卡在原地，变成死循环。
