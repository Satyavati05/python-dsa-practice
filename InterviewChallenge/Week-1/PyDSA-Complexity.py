# DAY 01 | Python DSA setup + complexity
# Learn: Big-O basics; input size n; time vs auxiliary space; O(1), O(n), O(n²).
# Practice: Running Sum of 1D Array;

def runningSum(nums):
    sum = 0
    for i in range(len(nums)):
        sum += nums[i]
        nums[i] = sum
    print(nums)
nums = [1,2,3,4,5]
runningSum(nums)  # Output: [1,3,6,10,15]

#  Find Numbers with Even Number of Digits
def evenDigits(nums):
    count = 0
    for num in nums:
        if len(str(num)) % 2 == 0:
            count += 1
    print(count)
nums = [12,345,2,6,7896, 34]
evenDigits(nums)  # Output: 2

# Approach: Trace operation counts; compare one loop with nested loops.
#YouTube focus: Explain why one full pass is O(n).
#■ Concept understood ■ Solved independently ■ Tested edge cases ■ Explained and recorded