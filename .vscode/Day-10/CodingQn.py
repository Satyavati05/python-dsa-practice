# Pattern: Fixed-size sliding window
# 1. Maximum Sum of a Subarray of Size K --(Easy). Given an array arr and an integer k, find the maximum sum of any contiguous subarray of exactly k elements.
def max_sum(arr, k):
    maximum = float('-inf')

    for i in range(len(arr) - k + 1):
        current_sum = 0

        for j in range(i, i + k):
            current_sum += arr[j]

        maximum = max(maximum, current_sum)

    return maximum
arr = [2, 1, 5, 1, 3, 2]
k = 3
print(max_sum(arr,k))




#2. Average of All Subarrays of Size K--(Easy).Given an array and an integer k, return the average of every contiguous subarray of exactly k elements.
#fixed sized sliding window
def average(arr,k):
    result = []

    for i in range(len(arr) - k+1):
        current_sum = 0
        for j in range(i,i+k):
            current_sum +=arr[j]
        average = current_sum/k

        result.append(average)
    return result

arr = [1, 3, 2, 6, 4, 1, 8, 2]
k = 2
print(average(arr,k))

    

#3. Maximum Number of Vowels in a Substring of Given Length--(Medium). Given a string s and an integer k, find the maximum number of vowels in any substring of length k.
def max_vowels(s, k):

    maximum = 0

    for i in range(len(s) - k + 1):

        count = 0

        for j in range(i, i + k):

            if s[j] in "aeiou":
                count += 1

        maximum = max(maximum, count)

    return maximum 

s = "satyavati"
k = 3
print(max_vowels(s,k))


#1. Range Sum Query – Immutable--(Easy)--[LeetCode 303]. Given an integer array nums, handle multiple queries of the form sumRange(left, right), returning the sum of elements between the two indexes, inclusive.

class NumArray:

    def __init__(self, nums):

        self.prefix = [0] * (len(nums) + 1)

        # Build prefix sum array
        for i in range(len(nums)):
            self.prefix[i + 1] = self.prefix[i] + nums[i]

    def sumRange(self, left, right):

        return self.prefix[right + 1] - self.prefix[left]
obj = NumArray([-2, 0, 3, -5, 2, -1])

print(obj.sumRange(0, 2))
print(obj.sumRange(2, 5))
print(obj.sumRange(0, 5))

# 2. Subarray Sum Equals K--(Medium)--[LeetCode 560]. Given an array of integers nums and an integer k, return the total number of continuous subarrays whose sum equals k.

def sum(nums,k):
    maximum = float('-inf')

    for i in range(len(nums) - k +1):
        current_sum = 0
        for j in range(i,i+k):
            current_sum += nums[j]
        maximum = max(maximum,current_sum)
    return maximum

nums = [2, 1, 5, 1, 3, 2, 0] #9, 10,11 ,6
k = 4
print(sum(nums,k))