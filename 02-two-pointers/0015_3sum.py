# 15. 3Sum — Medium
# https://leetcode.com/problems/3sum/
# Pattern: sort + fixed first number + two pointers (#167 inside a loop)
# Time: O(n^2) | Space: O(n) for the sorted copy (output not counted)
# Problem (summary): return all unique triplets [a, b, c] from nums with a + b + c == 0.
# Key idea: sort, fix numbers[i], then find two numbers summing to -numbers[i] with
# left/right pointers like #167. On a hit, save the triplet and move BOTH pointers.
# Skip duplicates: same numbers[i] as the previous i, and same numbers[left] after a hit.
# Mistakes hit: left/right set before the loop (must reset per i); return on first hit instead
# of collecting all; append(i) instead of the three values; right += 1 after a hit (infinite
# loop -> memory limit); numbers[i - 1] at i = 0 is the LAST element (needs i > 0).


class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        numbers = sorted(nums)
        result = []

        for i in range(len(nums)):
            left = i + 1
            right = len(numbers) - 1
            target = -numbers[i]

            if i > 0 and numbers[i] == numbers[i - 1]:
                continue

            while left < right:
                total = numbers[left] + numbers[right]

                if total > target:
                    right -= 1
                elif total < target:
                    left += 1
                else:
                    result.append([numbers[i], numbers[left], numbers[right]])
                    left += 1
                    right -= 1

                    while left < right and numbers[left] == numbers[left - 1]:
                        left += 1

        return result


if __name__ == "__main__":
    s = Solution()
    print(s.threeSum([-1, 0, 1, 2, -1, -4]))  # [[-1, -1, 2], [-1, 0, 1]]
    print(s.threeSum([0, 1, 1]))  # []
    print(s.threeSum([0, 0, 0]))  # [[0, 0, 0]]
    print(s.threeSum([-2, 0, 0, 2, 2]))  # [[-2, 0, 2]]
