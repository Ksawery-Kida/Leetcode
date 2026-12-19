// 217. Contains Duplicate — Easy (TypeScript version)
// https://leetcode.com/problems/contains-duplicate/
// Pattern: hash map counter
// Time: O(n) | Space: O(n)
// Problem (summary): return true if any value appears at least twice in nums.
// Key idea: count every number in a Map, then check if any count is above 1.
// Mistakes hit (first TypeScript): semicolon after `if (...)` before `{`; `} else {` braces;
// `map.set(x, + 1)` instead of `map.set(x, map.get(x)! + 1)`; `return false` inside the loop.

function containsDuplicate(nums: number[]): boolean {
  const count = new Map<number, number>();

  for (const x of nums) {
    if (count.has(x)) {
      count.set(x, count.get(x)! + 1);
    } else {
      count.set(x, 1);
    }
  }

  for (const [x, value] of count) {
    if (value > 1) {
      return true;
    }
  }

  return false;
}

console.log(containsDuplicate([1, 2, 3, 1])); // true
console.log(containsDuplicate([1, 2, 3, 4])); // false
console.log(containsDuplicate([])); // false
