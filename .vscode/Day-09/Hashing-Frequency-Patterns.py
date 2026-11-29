"""Hashing & frequency patterns
• Use dictionaries for counts, lookups and grouping; use sets for seen/not-seen checks.
• Practice Two Sum using a dictionary; first understand the brute-force version.
• Practice contains duplicate, valid anagram, first unique character / frequency count.
• Discuss average-case dictionary lookup as O(1), while remembering worst-case nuance.
Checkpoint: identify when a hash map can replace an inner loop.
"""

# Dictionary for frequency counting
s = "satyavati"
freq = {}
for ch in s:
    if ch in freq:
        freq[ch]+=1
    else:
        freq[ch]=1
    
print(freq)

# Set for tracking seen elements
number = [2,4,6,2,8,11,4,4]
seen = set()
for num in number:
    if num in seen:
        print("Duplicate:", num)
    else:
        seen.add(num)

# Practice Two Sum using a dictionary;first understand the brute-force version.Problem: Given an array of integers arr and an integer target, return the indices of two numbers whose sum equals the target. Assume exactly one valid answer exists.
def twoSum(arr,target):
    
    for i in range(len(arr)):
        for j in range(i+1, len(arr)):
            if arr[i] + arr[j] == target:
                return[i,j]
    return[]
arr = [2, 7, 11, 15]
target = 17 # Time complexity = O(n2), Space complexity = O(1)

print(twoSum(arr, target))


# Practice contains duplicate, valid anagram, first unique character / frequency count.

#Contains Duplicate..Given an array of integers, determine whether any value appears at least twice. Return True if a duplicate exists; otherwise return False.
def Duplicate(arr):

    seen = set()
    for ch in arr:
        if ch in seen:
            return True
        else:
            seen.add(ch)
    return False
    

arr1 = [1,3,2,5,7]
arr2 = [4,4,4,4]
print(Duplicate(arr1))
print(Duplicate(arr2))


# Valid Anagram..Two strings are called anagrams if they contain exactly the same characters with the same frequency, but their order can be different.
def anagram(s,t):
    if len(s) != len(t):
        return False


# First Unique character/frequency count
def freq_count(s):
    freq = {}

    for ch in s:
        if ch in freq:
            freq[ch] += 1
        else:
            freq[ch] = 1

    return freq


s = "banana"
print(freq_count(s))


# Discuss average-case dictionary lookup as O(1), while remembering worst-case nuance.
"""
A Python dictionary stores information in key-value pairs.
Python doesn't normally search through every key one by one. It uses a technique called hashing.
Hashing converts a key into a numerical hash value using a hash function.

Think of a dictionary as a collection of storage locations.
The hash function helps Python find where a key should be stored or searched for.

O(1) means constant time.

It doesn't mean the operation literally takes one second. It means the number of operations generally doesn't grow with the number of dictionary entries.
Average-case: O(1)
A collision happens when two different keys produce the same hash-table location.

For example, imagine:
- Key A maps to location 4.
- Key B also maps to location 4.
Python needs to handle both keys correctly.

This is called collision resolution.

When collisions become excessive, operations can take longer.
Worst-case: O(n)
In the worst case, a lookup may need to examine many entries.

Python's dictionary implementation is designed to handle collisions efficiently in normal use, so O(1) average-case performance is the standard expectation.

#Example...
for i in range(len(arr)):
    for j in range(i + 1, len(arr)):# two sum #brute force
        if arr[i] + arr[j] == target:  # Time Complex.-- O(n2)
            return [i, j]
# dictionary
def two_sum(arr, target):
    seen = {}
# O(n)--Time complexity
    for i in range(len(arr)):
        complement = target - arr[i]

        if complement in seen:
            return [seen[complement], i]

        seen[arr[i]] = i

    return []
"""

# Checkpoint: identify when a hash map can replace an inner loop. The goal is to recognise when a dictionary or set can eliminate an unnecessary inner loop. Look for these patterns in coding questions:
#Problem requirement	Useful structure
#Check whether an element appeared before	Set
#Count occurrences	Dictionary
#Find whether a complement exists	Dictionary
#Compare character frequencies	Dictionary
#Find common elements Set
#Find first unique character	Dictionary