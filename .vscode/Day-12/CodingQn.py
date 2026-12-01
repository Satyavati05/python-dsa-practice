#---------STACKS-------------

# Q1. Valid Parentheses Easy · LeetCode 20
#Given a string containing (), {}, and [], determine whether the brackets are valid.
def is_valid(str):
    stack = []
    pairs = {
        ")" : "(",
        "}" : "{",
        "]" : "["
    }

    for ch in str:
        if ch in "({[":
            stack.append(ch)
        else:
            if not stack:
                return False
            top = stack.pop()
            if top != pairs[ch]:
                return False
    return len(stack) == 0

print(is_valid("()[]{}"))  # True
print(is_valid("(]"))     # False
print(is_valid("{[]}"))   # True


        

# Q2. Min Stack Medium · LeetCode 155
# Design a stack that supports:- push(val)- pop()- top()- getMin()All operations must work in O(1) time.

class MinStack:

    def __init__(self):
        self.stack = []
        self.min_stack = []

    def push(self, val: int) -> None:
        self.stack.append(val)

        if not self.min_stack or val <= self.min_stack[-1]:
            self.min_stack.append(val)

    def pop(self) -> None:
        val = self.stack.pop()

        if val == self.min_stack[-1]:
            self.min_stack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.min_stack[-1]


    # Testing
ms = MinStack()

# Test 1
ms.push(5)
assert ms.top() == 5
assert ms.getMin() == 5

# Test 2: Negative numbers
ms.push(-2)
ms.push(-3)
assert ms.getMin() == -3

# Test 3: Remove minimum
ms.pop()
assert ms.getMin() == -2

# Test 4: Duplicate minimum
ms.push(-2)
ms.push(-2)
ms.pop()
assert ms.getMin() == -2

# Test 5: Increasing values
ms.push(10)
ms.push(20)
assert ms.getMin() == -2



print("All test cases passed!")



# Q3. Daily Temperatures Medium · LeetCode 739. Monotonic Stacks. It is frequently used in coding interviews.
# Given an array of daily temperatures, return how many days you must wait until a warmer temperature. If there is no future warmer day, return 0.

def dailyTemp(temp):
    n = len(temp)
    result = [0] * n

    for i in range(n):
        for j in range(i+1,n):
            if temp[j] < temp[i]:
                result[i] = j - 1

                break
    return result
temp = [71,72,74,65,70,65]
print(dailyTemp(temp))
# For every temperature:1. Look at the next day. 2. If the next temperature is warmer, calculate the difference in indices. 3. Otherwise, keep searching. 4. If no warmer temperature exists, store 0.




# ------------------QUEUES-----------------

# Q4. Number of Recent Calls Easy · LeetCode 933
#Implement a RecentCounter class that counts the number of requests received in the last 3000 milliseconds, including the current request.

from collections import deque

class RecentCounter:

    def __init__(self):
        self.queue = deque()

    def ping(self, t: int) -> int:

        # Add current request
        self.queue.append(t)

        # Remove outdated requests
        while self.queue and self.queue[0] < t - 3000:
            self.queue.popleft()

        # Return recent request count
        return len(self.queue)

rc = RecentCounter()

assert rc.ping(1) == 1
assert rc.ping(100) == 2
assert rc.ping(3001) == 3
assert rc.ping(3002) == 3

print("All test cases passed!")


# Q5. Implement Queue using Stacks Medium · LeetCode 232
# Implement a FIFO queue using only two stacks. Support:- push(x)- pop()- peek()- empty()


class MyQueue:

    def __init__(self):
        self.stack1 = []
        self.stack2 = []

    def push(self, x: int) -> None:
        self.stack1.append(x)

    def transfer(self):
        if not self.stack2:
            while self.stack1:
                self.stack2.append(self.stack1.pop())

    def pop(self) -> int:
        self.transfer()
        return self.stack2.pop()

    def peek(self) -> int:
        self.transfer()
        return self.stack2[-1]

    def empty(self) -> bool:
        return not self.stack1 and not self.stack2


q = MyQueue()

# Test 1: Single element
q.push(10)
assert q.peek() == 10
assert q.pop() == 10
assert q.empty() == True

# Test 2: Multiple elements
q.push(1)
q.push(2)
q.push(3)

assert q.peek() == 1
assert q.pop() == 1
assert q.pop() == 2
assert q.pop() == 3
assert q.empty() == True

# Test 3: Push after partial popping
q.push(5)
q.push(6)
assert q.pop() == 5

q.push(7)

assert q.pop() == 6
assert q.pop() == 7
assert q.empty() == True

# Test 4: Repeated peek
q.push(100)
assert q.peek() == 100
assert q.peek() == 100
assert q.pop() == 100

print("All test cases passed!")



# Q6. Design Circular Queue Medium · LeetCode 622
# Design a circular queue with a fixed capacity. Support:- enQueue(value)- deQueue()- Front()- Rear()- isEmpty()- isFull()Concepts: Front/rear pointers, modular arithmetic, circular indexing.


class MyCircularQueue:

    def __init__(self, k: int):
        self.queue = [0] * k
        self.k = k
        self.front = 0
        self.size = 0

    def enQueue(self, value: int) -> bool:

        if self.isFull():
            return False

        rear = (self.front + self.size) % self.k

        self.queue[rear] = value
        self.size += 1

        return True

    def deQueue(self) -> bool:

        if self.isEmpty():
            return False

        self.front = (self.front + 1) % self.k
        self.size -= 1

        return True

    def Front(self) -> int:

        if self.isEmpty():
            return -1

        return self.queue[self.front]

    def Rear(self) -> int:

        if self.isEmpty():
            return -1

        rear = (self.front + self.size - 1) % self.k

        return self.queue[rear]

    def isEmpty(self) -> bool:
        return self.size == 0

    def isFull(self) -> bool:
        return self.size == self.k


q = MyCircularQueue(3)

# Test 1: Insert into empty queue
assert q.enQueue(10) == True
assert q.Front() == 10
assert q.Rear() == 10

# Test 2: Insert multiple elements
assert q.enQueue(20) == True
assert q.enQueue(30) == True

# Test 3: Queue is full
assert q.isFull() == True
assert q.enQueue(40) == False

# Test 4: Remove front element
assert q.deQueue() == True
assert q.Front() == 20

# Test 5: Circular insertion
assert q.enQueue(40) == True
assert q.Rear() == 40

# Test 6: Remove all elements
assert q.deQueue() == True
assert q.deQueue() == True
assert q.deQueue() == True

# Test 7: Empty queue
assert q.isEmpty() == True
assert q.Front() == -1
assert q.Rear() == -1
assert q.deQueue() == False

print("All test cases passed!")

#---------------LINKED LISTS-----------------



#Q7. Reverse Linked List Easy · LeetCode 206
# Given the head of a singly linked list, reverse the list and return its new head.
# Concepts: prev, current, next, pointer manipulation.

class Solution:
    def reverseList(self, head):
        prev = None
        current = head

        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node

        return prev



# Q8. Remove Nth Node From End of List Medium · LeetCode 19
# Given the head of a linked list, remove the nth node from the end and return the head.
# Concepts: Two pointers, fast/slow pointers, dummy node.


# Define a linked-list node
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def removeNthFromEnd(self, head, n):
        dummy = ListNode(0)
        dummy.next = head

        slow = dummy
        fast = dummy

        # Move fast n + 1 steps ahead
        for i in range(n + 1):
            fast = fast.next

        # Move both pointers together
        while fast:
            slow = slow.next
            fast = fast.next

        # Remove the target node
        slow.next = slow.next.next

        return dummy.next


# Helper: Convert Python list into linked list
def create_linked_list(values):
    dummy = ListNode()
    current = dummy

    for value in values:
        current.next = ListNode(value)
        current = current.next

    return dummy.next


# Helper: Convert linked list into Python list
def linked_list_to_list(head):
    result = []

    while head:
        result.append(head.val)
        head = head.next

    return result


# Test the solution
solution = Solution()

head = create_linked_list([1, 2, 3, 4, 5])
result = solution.removeNthFromEnd(head, 5)

print(linked_list_to_list(result))


# Q9. Linked List Cycle II Medium · LeetCode 142
# Given the head of a linked list, return the node where the cycle begins. If there is no cycle, return None.
# Concepts: Floyd's Cycle Detection, slow/fast pointers, cycle entry.


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def detectCycle(self, head):
        slow = head
        fast = head

        # Phase 1: Detect cycle
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

            if slow == fast:
                break
        else:
            return None

        # Phase 2: Find cycle entry
        slow = head

        while slow != fast:
            slow = slow.next
            fast = fast.next

        return slow


# Helper: Create linked list with optional cycle
def create_linked_list(values, pos=-1):
    if not values:
        return None, []

    nodes = [ListNode(value) for value in values]

    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i + 1]

    if pos != -1:
        nodes[-1].next = nodes[pos]

    return nodes[0], nodes


# Test cases
solution = Solution()

test_cases = [
    ([3, 2, 0, -4], 1, 2),
    ([1, 2], 0, 1),
    ([1], -1, None),
    ([1, 2, 3, 4, 5], 2, 3),
    ([1, 2, 3], -1, None),
    ([7], 0, 7)
]

for values, pos, expected in test_cases:
    head, nodes = create_linked_list(values, pos)

    result = solution.detectCycle(head)

    actual = result.val if result else None

    # Check node identity, not just its value
    if expected is None:
        assert result is None
    else:
        expected_node = nodes[pos]
        assert result is expected_node

    print(
        f"PASS | Input: {values}, pos={pos} "
        f"| Expected: {expected} | Actual: {actual}"
    )

print("\nAll test cases passed!")
