# 128. Longest Consecutive Sequence — Medium
# https://leetcode.com/problems/longest-consecutive-sequence/
# Pattern: sort + running streak counter (like #485)
# Time: O(n log n) sort / O(n) set | Space: O(n)
# Problem (summary): return the length of the longest run of consecutive integers
# (x, x+1, x+2, ...) that can be built from nums; order in nums does not matter.
# Key idea: after sorting, consecutive numbers sit next to each other. Walk by INDEX from 1:
# numbers[x] == numbers[x-1] + 1 -> streak grows; equal to the previous -> duplicate, skip;
# otherwise the streak breaks and restarts at 1. Keep the best streak.
# Mistakes hit: numbers[-1] (last element of the list) instead of the previous one; looping over
# values while needing the neighbour (index needed); count started at 0 (counted gaps, not
# numbers); duplicates reset the streak; result 0 for a single element; empty list -> 0.
# Follow-up (O(n)): set version below (SolutionSet).


class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        if not nums:
            return 0

        numbers = sorted(nums)
        result = 1
        count = 1

        for x in range(1, len(numbers)):
            if numbers[x] == numbers[x - 1] + 1:
                count += 1
                result = max(result, count)
            elif numbers[x] == numbers[x - 1]:
                continue
            else:
                count = 1
        return result


if __name__ == "__main__":
    print(Solution().longestConsecutive([100, 4, 200, 1, 3, 2]))  # 4
    print(Solution().longestConsecutive([0, 3, 7, 2, 5, 8, 4, 6, 0, 1]))  # 9
    print(Solution().longestConsecutive([1, 2, 2, 3]))  # 3
    print(Solution().longestConsecutive([]))  # 0


# O(n) version with a set (2026-12-18):
# Key idea: only start counting at x when x - 1 is NOT in the set (x starts a run), then walk
# up with a separate `current` while current + 1 is in the set. Every number is walked once.
# Mistakes hit: numbers[x - 1] (index) instead of the value x - 1; while x + 1 never changes
# (infinite loop) -> moving `current`; count/current set once before the loop instead of per
# run; result = 1 returns 1 for [].
class SolutionSet:
    def longestConsecutive(self, nums: list[int]) -> int:
        numbers = set(nums)
        result = 0

        for x in numbers:
            if x - 1 not in numbers:
                current = x
                count = 1
                while current + 1 in numbers:
                    current += 1
                    count += 1
                result = max(result, count)

        return result


if __name__ == "__main__":
    print(SolutionSet().longestConsecutive([100, 4, 200, 1, 3, 2]))  # 4
    print(SolutionSet().longestConsecutive([1, 2, 2, 3]))  # 3
    print(SolutionSet().longestConsecutive([]))  # 0
