// 169. Majority Element — Easy (TypeScript version)
// https://leetcode.com/problems/majority-element/
// Pattern: hash map counter
// Time: O(n) | Space: O(n)
// Problem (summary): return the element that appears more than n / 2 times (always exists).
// Key idea: count every number in a Map, then return the key whose count is above n / 2.
// Mistakes hit: `for (const of nums)` without a name; `d.get(x)! = 1` instead of `+ 1`;
// `! ==` with a space (must be `!==`); compared the count to 1 and returned the count
// instead of the key.

function majorityElement(nums: number[]): number {
  const d = new Map<number, number>();

  for (const x of nums) {
    if (d.has(x)) {
      d.set(x, d.get(x)! + 1);
    } else {
      d.set(x, 1);
    }
  }

  for (const [k, v] of d) {
    if (v > nums.length / 2) {
      return k;
    }
  }
}

console.log(majorityElement([3, 2, 3])); // 3
console.log(majorityElement([2, 2, 1, 1, 1, 2, 2])); // 2
