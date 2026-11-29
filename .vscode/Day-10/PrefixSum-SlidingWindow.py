#Prefix sums & sliding-window introduction
#Prefix sum: build cumulative totals and answer range-sum questions.
# A prefix sum is a new array in which each element stores the sum of all elements from the beginning up to that position.
arr = [2, 4, 9, 5, 3]

prefix = []
total = 0

for num in arr:
    total += num
    prefix.append(total)

print(prefix)

#Before sliding window, this is important. A subarray is a continuous/contiguous part of an array. You cannot skip elements in between.

#Sliding window: maintain a window rather than recomputing every subarray. Imagine an array and a window that covers a few consecutive elements.Instead of calculating every possible group from scratch, we move the window and update its sum.


#Practice: running/prefix sum, maximum sum of a fixed-size subarray, basic subarray sum.

# Build a prefix sum array
def prefix_sum(arr):
    prefix = []
    total = 0

    for num in arr:
        total += num
        prefix.append(total)


    return prefix
print(prefix_sum([3, 1, 4, 2]))

#Maximum sum of a fixed-size subarray...Fixed-size sliding window..Problem: Given an array and an integer k, find the maximum sum of any contiguous subarray containing exactly k elements.
def max_sum_subarray(arr, k):
    window_sum = 0

    # Step 1: Calculate the first window sum
    for i in range(k):
        window_sum += arr[i]

    # Step 2: Store the first window sum as maximum
    max_sum = window_sum

    # Step 3: Slide the window
    for i in range(k, len(arr)):

        # Remove outgoing element
        window_sum -= arr[i - k]

        # Add incoming element
        window_sum += arr[i]

        # Update maximum sum
        max_sum = max(max_sum, window_sum)

    return max_sum


arr = [2, 1, 5, 1, 3, 2]
k = 3

print(max_sum_subarray(arr, k))




#Basic subarray sum This phrase can refer to different problems, so let's start with a foundational version.Range sum Prefix sum
# Problem: Given an array, calculate the sum of elements between two given indices left and right, inclusive.

def range_sum(arr, left, right):
    prefix = []
    total = 0

    # Step 1: Build prefix sum
    for num in arr:
        total += num
        prefix.append(total)

    # Step 2: Calculate range sum
    if left == 0:
        return prefix[right]

    return prefix[right] - prefix[left - 1]


arr = [2, 4, 1, 5, 3]

print(range_sum(arr, 2, 3))


#Draw the window on paper and trace each update.
def max_sum_subarray(arr, k):
    window_sum = 0

    # Step 1: Calculate the first window
    for i in range(k):
        window_sum += arr[i]

    max_sum = window_sum

    # Step 2: Slide the window
    for i in range(k, len(arr)):
        window_sum -= arr[i - k]  # Remove outgoing element
        window_sum += arr[i]      # Add incoming element

        max_sum = max(max_sum, window_sum)

    return max_sum


arr = [2, 1, 5, 1, 3, 2]
k = 3

print(max_sum_subarray(arr, k))
#Checkpoint: distinguish fixed-size window from a variable-size window. Focus on understanding, not speed.