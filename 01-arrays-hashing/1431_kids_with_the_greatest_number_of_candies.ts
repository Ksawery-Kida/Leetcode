// 1431. Kids With the Greatest Number of Candies — Easy (TypeScript version)
// https://leetcode.com/problems/kids-with-the-greatest-number-of-candies/
// Pattern: max + single pass
// Time: O(n) | Space: O(n) for the output
// Problem (summary): for each kid, true if candies[i] + extraCandies >= max(candies).
// Key idea: find the max once before the loop (Math.max(...candies)), then compare each kid.
// Redo 2026-12-21 (TypeScript): `const maximum: Math.max(...)` (colon is for types, `=` assigns);
// wrote `x > extraCandies` instead of `x + extraCandies` in the condition.

function kidsWithCandies(candies: number[], extraCandies: number): boolean[] {
  const result: boolean[] = [];
  const maximum = Math.max(...candies);

  for (const x of candies) {
    if (x + extraCandies >= maximum) {
      result.push(true);
    } else {
      result.push(false);
    }
  }

  return result;
}

console.log(kidsWithCandies([2, 3, 5, 1, 3], 3)); // [true, true, true, false, true]
console.log(kidsWithCandies([4, 2, 1, 1, 2], 1)); // [true, false, false, false, false]
