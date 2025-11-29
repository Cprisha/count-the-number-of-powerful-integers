# Unique approach to Count the Number of Powerful Numbers
Using permutation-combination to in a digit DP style counting form to count the number of powerful numbers.
[LeetCode Problem #2999](https://leetcode.com/problems/count-the-number-of-powerful-integers/)

## Problem Summary:
Given start, finish, limit and s. To find the number of powerful integers (containing s) between start and finsih which have ≤ s number of digits.

## Approach:
1. **Fix the Suffix s**
   - every valid number has a suffix s
2. **Count the number of free spaces, i.e., possible number of digits in prefix**
   - Let k = len(str(finish_val)) - len(s).
   - These k digits form the prefix, which can vary freely under the digit limit.
   - Number of free spaces = k digits in the prefix.
3. **Using pnc count number of valid prefixes**
   - Count how many k-digit numbers ≤ prefix bound with all digits ≤ limit.
   - Multiply choices per digit; stop if a digit exceeds the limit.
   - Include the prefix itself if fully valid.
4. **Limit using start and finish**
   - Compare suffix of a number with s to decide if prefix can reach the bound or must be smaller.
   - Computing the final count

## Edge Cases
- suffix digit > limit → returns 0
- k = 0 → correctly handles exact match case
- If x < smallest full power → returns 0
- if prefix bound is too large → returns full count
- if number of digits in prefix bound > limit → early stop
- p exactly valid → +1 logic correct
- suffix < s / suffix ≥ s  → correctky adjusts prefix

## Advantages
- Avoids full DP
- Work for large cases
- Easier to understand and reason about
