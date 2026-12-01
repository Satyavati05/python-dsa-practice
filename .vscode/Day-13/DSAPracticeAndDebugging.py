# Day 13 — Mixed DSA practice & debugging
# Choose 5–6 easy problems from arrays, strings, hashing, two pointers and binary search.
# for each: restate the problem, write examples, consider edge cases, choose an approach, code, test.
# After solving, write time and space complexity; compare with a better approach if one exists.
# Re-solve one previously difficult problem without looking at the old solution.
# Checkpoint: focus on communicating your reasoning, not the number of questions completed.


#Problem 1 — Second Largest Element Easy · Arrays
#Given an array of positive integers, return the second-largest distinct element. If a second-largest distinct element doesn't exist, return -1.
def secondLargest(arr):
    first = second = float('-inf')
    for num in arr:
        if num > first:
            second = first
            first = num
        elif first > num > second:
            second = num
    return second if second != float('-inf') else -1
arr = []
print(secondLargest(arr))  # Output: -1

#Problem 2 — Valid Anagram Easy Hashing · Strings
#Given two strings s and t, return True if t is an anagram of s, and False otherwise.An anagram is a word or phrase formed by rearranging all the letters of another word or phrase, using every letter exactly once.
def anagram(s,t):
    if len(s) != len(t):
        return False
def freqCount(s):
    freq = {}
    for ch in s:
        if ch in freq:
            freq[ch]+=1
        else:
            freq[ch] = 1
    return freq
s = "Nathram"
print(freqCount(s))

# Problem 3 — Two Sum(Easy–Medium)
#Concepts: Hash map, complement lookup, replacing nested loops.
#Given an array and a target, return the indices of two numbers whose sum equals the target.
def twoSum(arr,target):
    seen = {}

    for i in range(len(arr)):
        complement = target - arr[i]
        if complement in seen:
           return [seen[complement], i ]
        seen[arr[i]] = i

    return []

arr = [2,4,6,8,6,3]
target = 10
print(twoSum(arr,target))

# Problem 4 Move zeroes   --two pointers
# Given an integer array nums, move all 0s to the end of it while maintaining the relative order of the non-zero elements.

def moveZeroes(nums):
    left = 0
    for right in range(len(nums)):
        if nums[right] != 0:
            nums[left], nums[right] = nums[right], nums[left]
            left += 1
    return nums
nums = [0,1,0,3,12]
print(moveZeroes(nums))  # Output: [1, 3, 12, 0, 0]

#Problem 5- Contains Duplicate(EASY)
#Concepts: Set, membership checking, seen/not-seen.
#Given an integer array, return True if any element appears more than once. Otherwise, return False.
def dup(arr):
    seen = set()

    for ch in arr:
        if ch in seen:
            return True
        else:
            seen.add(ch)
    return False
arr1 = [2,4,6,8,9]
arr2 = [2,3,4,5,2]
print(dup(arr1))
print(dup(arr2))

# Problem 5 — Search Insert Position Easy Binary Search
 # Given a sorted array of distinct integers nums and a target value target, return the index if the target is found. If the target is not found, return the index where it would be inserted in order to maintain the sorted order.
# You must write an algorithm with O(log n) time complexity.
def searchInsert(nums, target):
    low = 0
    high = len(nums) - 1
    while low <= high:
        mid = (low + high) // 2
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return low
nums= [1,2,3,4,5,6]
target = 3
print(searchInsert(nums,target))  # Output: 2

