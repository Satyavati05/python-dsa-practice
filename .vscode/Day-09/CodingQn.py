#Problem 1 — Contains Duplicate(EASY)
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

#Problem 2 — Valid Anagram(EASY)
#Concepts: Dictionary, frequency counting, character comparison.
#Given two strings s and t, determine whether t is an anagram of s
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