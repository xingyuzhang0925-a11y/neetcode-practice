"""
Valid Palindrome (Easy · Two Pointers)
笔记见 valid_palindrome.md / Notes: valid_palindrome.md
"""


# ---------- 写法 1：清洗后翻转 Reverse string · O(n) time, O(n) space ----------
class SolutionReverse:
    def isPalindrome(self, s: str) -> bool:
        newStr = ""
        for c in s:
            if c.isalnum():                     # 只留字母和数字
                newStr += c.lower()             # 统一成小写
        return newStr == newStr[::-1]           # 和倒过来的自己比


# ---------- 写法 2：双指针 Two pointers · O(n) time, O(1) space ✅ ----------
class Solution:
    def isPalindrome(self, s: str) -> bool:
        l, r = 0, len(s) - 1                    # 左手指最左，右手指最右
        while l < r:
            while l < r and not s[l].isalnum(): # 左边不是字母数字 → 跳过
                l += 1
            while r > l and not s[r].isalnum(): # 右边不是字母数字 → 跳过
                r -= 1
            if s[l].lower() != s[r].lower():    # 对不上 → 不是回文
                return False
            l += 1                              # 对上了 → 两边一起往中间走
            r -= 1
        return True


# ---------- 自己测一下 / Quick tests ----------
if __name__ == "__main__":
    for cls in [SolutionReverse, Solution]:
        sol = cls()
        assert sol.isPalindrome("Was it a car or a cat I saw?") is True
        assert sol.isPalindrome("tab a cat") is False
        assert sol.isPalindrome("A man, a plan, a canal: Panama") is True
        assert sol.isPalindrome(" ") is True
        assert sol.isPalindrome(".,") is True
        assert sol.isPalindrome("0P") is False
    print("All tests passed ✅")
