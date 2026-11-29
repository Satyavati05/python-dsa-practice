# Day 12 — Stacks, queues & recursion review
# Stack: LIFO; use list append()/pop(). Queue: FIFO; learn collections.deque.

"""
STACK-------LIFO
A stack is a data structure that can hold many elements, and the last element added is the first one to be removed.

Like a pile of pancakes, the pancakes are both added and removed from the top. So when removing a pancake, it will always be the last pancake you added. This way of organizing elements is called LIFO: Last In First Out.

Basic operations we can do on a stack are:

Push: Adds a new element on the stack.
Pop: Removes and returns the top element from the stack.
Peek: Returns the top (last) element on the stack.
isEmpty: Checks if the stack is empty.
Size: Finds the number of elements in the stack.
Stacks can be implemented by using arrays or linked lists.

Stacks can be used to implement undo mechanisms, to revert to previous states, to create algorithms for depth-first search in graphs, or for backtracking.

Reasons to implement stacks using lists/arrays:

Memory Efficient: Array elements do not hold the next elements address like linked list nodes do.
Easier to implement and understand: Using arrays to implement stacks require less code than using linked lists, and for this reason it is typically easier to understand as well.
A reason for not using arrays to implement stacks:

Fixed size: An array occupies a fixed part of the memory. This means that it could take up more memory than needed, or if the array fills up, it cannot hold more elements.

A reason for using linked lists to implement stacks:
Dynamic size: The stack can grow and shrink dynamically, unlike with arrays.

Reasons for not using linked lists to implement stacks:
Extra memory: Each stack element must contain the address to the next element (the next linked list node).
Readability: The code might be harder to read and write for some because it is longer and more complex.

Common Stack Applications
Stacks are used in many real-world scenarios:
Undo/Redo operations in text editors
Browser history (back/forward)
Function call stack in programming
Expression evaluation


"""
stack = []

stack.append(10)
stack.append(20)
stack.append(30)

print(stack)  # [10, 20, 30]

removed = stack.pop()

print(removed)  # 30
print(stack)    # [10, 20]

"""
QUEUE-------FIFO

Think of a queue as people standing in line in a supermarket.
The first person to stand in line is also the first who can pay and leave the supermarket.

Basic operations we can do on a queue are:
Enqueue: Adds a new element to the queue.
Dequeue: Removes and returns the first (front) element from the queue.
Peek: Returns the first element in the queue.
isEmpty: Checks if the queue is empty.
Size: Finds the number of elements in the queue.
Queues can be implemented by using arrays or linked lists.
Queues can be used to implement job scheduling for an office printer, order processing for e-tickets, or to create algorithms for breadth-first search in graphs.

Reasons for using linked lists to implement queues:
Dynamic size: The queue can grow and shrink dynamically, unlike with arrays.
No shifting: The front element of the queue can be removed (dequeue) without having to shift other elements in the memory.

Reasons for not using linked lists to implement queues:
Extra memory: Each queue element must contain the address to the next element (the next linked list node).
Readability: The code might be harder to read and write for some because it is longer and more complex.

Common Queue Applications
Queues are used in many real-world scenarios:
Task scheduling in operating systems
Breadth-first search in graphs
Message queues in distributed systems
"""

from collections import deque

queue = deque()

queue.append("A")
queue.append("B")
queue.append("C")

print(queue)

removed = queue.popleft()

print(removed)  # A
print(queue)    # deque([B, C])

# Practice valid parentheses and a simple queue simulation.
# DSA Problem 1 — Valid Parentheses[Easy]
# A string containing only (), {}, and [], determine whether the brackets are valid.A string is valid if: 1. Every opening bracket has a matching closing bracket. 2. Brackets close in the correct order.
def is_valid(s):
    stack = []

    pairs = {
        ")": "(",
        "}": "{",
        "]": "["
    }

    for ch in s:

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

# DSA Problem 2 — Simple Queue Simulation .Suppose customers arrive at a service counter. Perform these operations: 1. Add customer 101.2. Add customer 102. 3. Add customer 103. 4. Serve one customer. 5. Add customer 104. 6. Serve one customer.
from collections import deque

queue = deque()

queue.append(101)
queue.append(102)
queue.append(103)

print(queue)

print("Served:", queue.popleft())

queue.append(104)

print(queue)

print("Served:", queue.popleft())

print("Remaining:", queue)

# Review recursion: factorial, power, GCD or print 1..n / n..1; trace calls by hand.
# Recursion occurs when a function calls itself to solve a smaller version of the same problem. Every recursive function needs: 1. Base case: When should recursion stop? 2. Recursive case: How does the problem become smaller?
def factorial(n):   # factorial
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n-1)
print(factorial(5)) # 120

# power
def pow(base, exp):
    if exp == 0:
        return 1
    else:
        return base * pow(base, exp-1)

print(pow(2,4)) # 16

#gcd using recursion
def gcd(a, b):

    if b == 0:
        return a

    return gcd(b, a % b)

print(gcd(13, 130))  # 13


# Know what a linked list is conceptually; do not spend this day on advanced implementation.
#Checkpoint: explain LIFO vs FIFO and identify a stack use case.

"""
A Linked List is, as the word implies, a list where the nodes are linked together. Each node contains data and a pointer. The way they are linked together is that each node points to where in the memory the next node is placed. 

The easiest way to understand linked lists is perhaps by comparing linked lists with arrays.

Linked lists consist of nodes, and is a linear data structure we make ourselves, unlike arrays which is an existing data structure in the programming language that we can use.

Nodes in a linked list store links to other nodes, but array elements do not need to store links to other elements.

These are some key linked list properties, compared to arrays:

Linked lists are not allocated to a fixed size in memory like arrays are, so linked lists do not require to move the whole list into a larger memory space when the fixed memory space fills up, like arrays must.
Linked list nodes are not laid out one right after the other in memory (contiguously), so linked list nodes do not have to be shifted up or down in memory when nodes are inserted or deleted.
Linked list nodes require more memory to store one or more links to other nodes. Array elements do not require that much memory, because array elements do not contain links to other elements.
Linked list operations are usually harder to program and require more lines than similar array operations, because programming languages have better built in support for arrays.
We must traverse a linked list to find a node at a specific position, but with arrays we can access an element directly by writing myArray[5].

There are three basic forms of linked lists:

Singly linked lists
Doubly linked lists
Circular linked lists
A singly linked list is the simplest kind of linked lists. It takes up less space in memory because each node has only one address to the next node.

A doubly linked list has nodes with addresses to both the previous and the next node, like in the image below, and therefore takes up more memory. But doubly linked lists are good if you want to be able to move both up and down in the list.

A circular linked list is like a singly or doubly linked list with the first node, the "head", and the last node, the "tail", connected.

In singly or doubly linked lists, we can find the start and end of a list by just checking if the links are null. But for circular linked lists, more complex code is needed to explicitly check for start and end nodes in certain applications.

Circular linked lists are good for lists you need to cycle through continuously.

Basic things we can do with linked lists are:

Traversal
Remove a node
Insert a node
Sort
"""