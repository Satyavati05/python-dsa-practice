# Day 14 — Mini assessment, revision & next steps
# • 60-minute assessment: 1 string problem, 1 array problem, 1 dictionary/hash problem, 1 search/logic problem.
# • For each question, explain brute force first, then improve if possible; test edge cases.
# • Review your notes and create a personal Python syntax + DSA pattern sheet.
# • Choose the next 4-week focus: arrays/hash maps, two pointers, sliding window, binary search, then stacks/queues and recursion.
# Finish line: a working foundation, a record of attempted problems, and a clear list of topics to continue—not mastery of all DSA.


# Nearest Multiple of 10----string----easy. A string s is given to represent a positive number. The task is to round s to the nearest multiple of 10.  If you have two multiples equally apart from s, choose the smallest element among them.

class Solution:
    def roundToNearest(self, s):
        last = int(s[-1])

        if last <= 5:
            return s[:-1] + '0'

        digits = list(s[:-1])
        i = len(digits) - 1

        while i >= 0 and digits[i] == '9':
            digits[i] = '0'
            i -= 1

        if i >= 0:
            digits[i] = str(int(digits[i]) + 1)
        else:
            digits.insert(0, '1')

        return ''.join(digits) + '0'

s = "27"
solution = Solution()
print(solution.roundToNearest(s))  # Output: "20"

# Min and Max in an array----array----easy. Given an array of integers, find the minimum and maximum elements in the array.

class Solution:
    def getMinMax(self, arr):
        minElement = arr[0]
        maxElement = arr[0]

        for num in arr:
            if num < minElement:
                minElement = num

            if num > maxElement:
                maxElement = num

        return [minElement, maxElement]
# Remove duplicates from unsorted array----hashing----easy. Given an array arr[] of integers which may or may not contain duplicate elements. Your task is to remove duplicate elements. Your result should have elements according their first appearance in the input array.
def removeDuplicate(self, arr):
        # code here
        seen = set()
        result = []
        
        for num in arr:
            
            if num not in seen:
                seen.add(num)
                result.append(num)
                

        return result

# search an element in an array--linear search

class Solution:
    def search(self, arr, x):
        # code here
        for i in range(len(arr)):
            if arr[i] == x:
                return i
        return -1
