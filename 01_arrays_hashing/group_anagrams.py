"""
Group Anagrams (Medium · Arrays & Hashing)
笔记见 group_anagrams.md / Notes: group_anagrams.md
"""

from collections import defaultdict
from typing import List


# ---------- 写法 1：排序当钥匙 Sorting · O(m · n log n) time, O(m · n) space ----------
class SolutionSorting:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)                 # 钥匙 -> 这一组的单词
        for s in strs:
            key = "".join(sorted(s))            # "tops" -> "opst"
            res[key].append(s)                  # 同一把钥匙放同一组
        return list(res.values())


# ---------- 写法 2：数字母当钥匙 Hash table (count) · O(m · n) time, O(m) extra space ✅ ----------
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)
        for s in strs:
            count = [0] * 26                    # 26 个格子，跟 Valid Anagram 一样
            for c in s:
                count[ord(c) - ord('a')] += 1
            res[tuple(count)].append(s)         # 列表不能当钥匙，要变成 tuple
        return list(res.values())


# ---------- 自己测一下 / Quick tests ----------
def normalise(groups):
    return sorted(sorted(g) for g in groups)


if __name__ == "__main__":
    for cls in [SolutionSorting, Solution]:
        sol = cls()
        assert normalise(sol.groupAnagrams(["act", "pots", "tops", "cat", "stop", "hat"])) == \
            normalise([["hat"], ["act", "cat"], ["stop", "pots", "tops"]])
        assert normalise(sol.groupAnagrams(["x"])) == [["x"]]
        assert normalise(sol.groupAnagrams([""])) == [[""]]
    print("All tests passed ✅")
