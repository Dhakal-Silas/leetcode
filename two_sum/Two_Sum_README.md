# Two Sum Problem

## ❓ Question
Given an array of integers `nums` and an integer `target`, return **indices of the two numbers** such that they add up to `target`.

You may assume that each input would have **exactly one solution**, and you may not use the same element twice.

**Example:**
```python
nums = [2, 7, 11, 15]
target = 9
# Output: [0, 1] because nums[0] + nums[1] = 2 + 7 = 9
```

---

---

## ✅ Solution
```python
class Solution:
    def two_sum(self, nums, target):
        seen = {}
        for i, num in enumerate(nums):
            cp_num = target - num  # counterpart number
            if cp_num in seen:
                return [seen[cp_num], i]
            seen[num] = i
        return None
```

---

## 1️⃣ Approach
- Use a **hash map (dictionary)** to store visited numbers with their indices.  
- For each number `num`, compute its **counterpart number**:
  ```python
  cp_num = target - num
  ```
- If `cp_num` exists in `seen`, return `[seen[cp_num], i]`.  
- Otherwise, add the current number with its index to `seen`.  

---

## 2️⃣ Example Walkthrough
**Input:**
```python
nums = [3, 2, 4]
target = 6
```

**Steps:**
1. `i = 0, num = 3 → cp_num = 3 → not in seen → store {3:0}`  
2. `i = 1, num = 2 → cp_num = 4 → not in seen → store {3:0, 2:1}`  
3. `i = 2, num = 4 → cp_num = 2 → found in seen (index 1)`  

**Output:**
```python
[1, 2]
```

---

## 3️⃣ Complexity Analysis
- **Time Complexity:** `O(n)` → single pass through array  
- **Space Complexity:** `O(n)` → dictionary stores up to `n` elements  

---

## 4️⃣ Key Idea
The main trick is to use a **dictionary for instant lookups** of the counterpart number (`target - num`).  
This avoids brute-force `O(n²)` comparisons and makes the algorithm efficient.
