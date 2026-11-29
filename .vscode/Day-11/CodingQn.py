# Question 1 —Easy[Binary Search] — LeetCode 704
#Given a sorted array of integers nums and an integer target, return the index of the target. If it doesn't exist, return -1.
#Concepts to practise:left, right, and mid | How to eliminate half the search space | Loop termination (Target: O(log n) time, O(1) space)
def sortedArray(nums, target):
    left = 0
    right = len(nums) - 1

    while left <= right:
        mid = (left +right) //2

        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            left = mid +1
        else:
            right = mid-1
    return -1

nums = [-1, 0, 3, 5, 12, 9]
target = 5  # Output: 3
print(sortedArray(nums,target))


# Question 2 — Easy[Search Insert Position]— LeetCode 35
# Given a sorted array of distinct integers and a target, return the index if the target is found. Otherwise, return the index where it would be inserted to maintain sorted order.
# Concepts to practise:Binary search when the target is absent | Understanding why left gives the insertion position | Boundary conditions | Target: O(log n) time, O(1) space
def sortArr(nums, target):
    left = 0
    right = len(nums)-1

    while left <=right:
        mid =(left +right) //2
        if nums[mid] == target:
            return mid
        elif nums[mid] < right:
            left = mid -1
        else:
            right = mid - 1

    return left
        

nums = [1, 3, 5, 6]
target = 2 #Output: 1
print(sortArr(nums,target))


# Question 3 — Medium-Find First and Last Position of Element in Sorted Array — LeetCode 34
# Given a sorted array of integers, find the starting and ending position of a given target. If the target is not found, return [-1, -1].
# Concepts to practise: Finding the first occurrence | Finding the last occurrence | Modifying binary search to handle duplicates | Performing two binary searches | Target: O(log n) time, O(1) space


class Solution:
    def searchRange(nums, target):

        def findFirst():
            left = 0
            right = len(nums) - 1
            result = -1

            while left <= right:
                mid = (left + right) // 2

                if nums[mid] == target:
                    result = mid
                    right = mid - 1

                elif nums[mid] < target:
                    left = mid + 1

                else:
                    right = mid - 1

            return result

        def findLast():
            left = 0
            right = len(nums) - 1
            result = -1

            while left <= right:
                mid = (left + right) // 2

                if nums[mid] == target:
                    result = mid
                    left = mid + 1

                elif nums[mid] < target:
                    left = mid + 1

                else:
                    right = mid - 1

            return result

        return [findFirst(), findLast()]
    nums = [1, 2, 2, 2, 2, 3, 4, 5]
    target = 2 #[1,4]
    print(searchRange(nums, target))
