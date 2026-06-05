import json
import random

questions = [
    # Topic 1: Algorithm Analysis
    {
        "id": "q1", "topic": "Algorithm Analysis", "difficulty": "Easy",
        "question": "What is the worst-case time complexity of accessing an element in an array by its index?",
        "options": [
            {"id": "A", "text": "O(1)"},
            {"id": "B", "text": "O(n)"},
            {"id": "C", "text": "O(log n)"},
            {"id": "D", "text": "O(n^2)"}
        ],
        "correctAnswer": "A",
        "explanation": "Arrays provide O(1) constant time access because elements are stored in contiguous memory locations, allowing direct memory address calculation."
    },
    {
        "id": "q2", "topic": "Algorithm Analysis", "difficulty": "Medium",
        "question": "Which asymptotic notation provides a tight bound for a function?",
        "options": [
            {"id": "A", "text": "Big O (O)"},
            {"id": "B", "text": "Big Omega (Ω)"},
            {"id": "C", "text": "Big Theta (Θ)"},
            {"id": "D", "text": "Little o (o)"}
        ],
        "correctAnswer": "C",
        "explanation": "Big Theta (Θ) provides both an upper and lower bound, hence it is a tight bound on the asymptotic growth of a function."
    },
    {
        "id": "q3", "topic": "Algorithm Analysis", "difficulty": "Hard",
        "question": "What is the time complexity of the following code snippet?",
        "codeSnippet": "for(int i = 1; i <= n; i *= 2) {\n  for(int j = 1; j <= n; j++) {\n    // constant time operations\n  }\n}",
        "options": [
            {"id": "A", "text": "O(n^2)"},
            {"id": "B", "text": "O(n log n)"},
            {"id": "C", "text": "O(n)"},
            {"id": "D", "text": "O(log n)"}
        ],
        "correctAnswer": "B",
        "explanation": "The outer loop runs log_2(n) times because i is multiplied by 2 each iteration. The inner loop runs exactly n times. Total time is n * log(n)."
    },
    {
        "id": "q4", "topic": "Algorithm Analysis", "difficulty": "Medium",
        "question": "If an algorithm requires space proportional to the input size, its space complexity is:",
        "options": [
            {"id": "A", "text": "O(1)"},
            {"id": "B", "text": "O(n)"},
            {"id": "C", "text": "O(log n)"},
            {"id": "D", "text": "O(n^2)"}
        ],
        "correctAnswer": "B",
        "explanation": "Space proportional to input size n means it scales linearly with n, so the space complexity is O(n)."
    },

    # Topic 2: Arrays
    {
        "id": "q5", "topic": "Arrays", "difficulty": "Easy",
        "question": "What happens if you try to insert an element into an array that is already full?",
        "options": [
            {"id": "A", "text": "The element replaces the last element"},
            {"id": "B", "text": "Array overflow error / Out of bounds"},
            {"id": "C", "text": "The array automatically resizes"},
            {"id": "D", "text": "The element is ignored"}
        ],
        "correctAnswer": "B",
        "explanation": "Standard static arrays have a fixed size. Attempting to add past their capacity causes an overflow or out of bounds error. Dynamic arrays abstract this by creating a new larger array internally."
    },
    {
        "id": "q6", "topic": "Arrays", "difficulty": "Medium",
        "question": "In a dynamically allocated array (like vector in C++ or ArrayList in Java), what is the amortized time complexity of an append operation?",
        "options": [
            {"id": "A", "text": "O(1)"},
            {"id": "B", "text": "O(n)"},
            {"id": "C", "text": "O(log n)"},
            {"id": "D", "text": "O(n^2)"}
        ],
        "correctAnswer": "A",
        "explanation": "While resizing takes O(n), it happens infrequently (e.g. doubling size). When spread across all insertions, the amortized cost per insertion is O(1)."
    },
    {
        "id": "q7", "topic": "Arrays", "difficulty": "Hard",
        "question": "You are given an array of size n containing elements from 1 to n-1. One element is duplicated. What is the optimal time/space complexity to find the duplicate?",
        "options": [
            {"id": "A", "text": "O(n) time, O(n) space"},
            {"id": "B", "text": "O(n log n) time, O(1) space"},
            {"id": "C", "text": "O(n) time, O(1) space"},
            {"id": "D", "text": "O(n^2) time, O(1) space"}
        ],
        "correctAnswer": "C",
        "explanation": "Using Floyd's Tortoise and Hare algorithm (cycle detection) or by marking visited indices with negative signs, we can find the duplicate in O(n) time and O(1) extra space."
    },
    {
        "id": "q8", "topic": "Arrays", "difficulty": "Easy",
        "question": "Which operation is typically O(n) in an unsorted array?",
        "options": [
            {"id": "A", "text": "Accessing the 5th element"},
            {"id": "B", "text": "Updating the 10th element"},
            {"id": "C", "text": "Searching for a specific value"},
            {"id": "D", "text": "Getting the size of the array"}
        ],
        "correctAnswer": "C",
        "explanation": "In an unsorted array, you must perform a linear search to find a value, which takes O(n) time in the worst case."
    },

    # Topic 3: Linked Lists
    {
        "id": "q9", "topic": "Linked Lists", "difficulty": "Easy",
        "question": "What is the primary advantage of a linked list over an array?",
        "options": [
            {"id": "A", "text": "O(1) random access time"},
            {"id": "B", "text": "Dynamic size and ease of insertion/deletion"},
            {"id": "C", "text": "Better cache locality"},
            {"id": "D", "text": "Less memory overhead"}
        ],
        "correctAnswer": "B",
        "explanation": "Linked lists can grow dynamically and allow O(1) insertions/deletions if the pointer to the node is known. Arrays have fixed sizes and require shifting elements."
    },
    {
        "id": "q10", "topic": "Linked Lists", "difficulty": "Medium",
        "question": "In a Doubly Linked List, each node contains:",
        "options": [
            {"id": "A", "text": "Data and a reference to the next node"},
            {"id": "B", "text": "Data and references to both the next and previous nodes"},
            {"id": "C", "text": "Data and a reference to the head node"},
            {"id": "D", "text": "Only data"}
        ],
        "correctAnswer": "B",
        "explanation": "A doubly linked list node contains the data, a pointer to the next node, and a pointer to the previous node, allowing bidirectional traversal."
    },
    {
        "id": "q11", "topic": "Linked Lists", "difficulty": "Hard",
        "question": "How can you detect a cycle in a singly linked list in O(n) time and O(1) space?",
        "options": [
            {"id": "A", "text": "Use a hash set to store visited nodes"},
            {"id": "B", "text": "Reverse the linked list"},
            {"id": "C", "text": "Use two pointers moving at different speeds (Floyd's algorithm)"},
            {"id": "D", "text": "Recursively traverse the list"}
        ],
        "correctAnswer": "C",
        "explanation": "Floyd's Cycle-Finding Algorithm uses a slow pointer (1 step) and a fast pointer (2 steps). If they meet, a cycle exists. This uses O(n) time and O(1) space."
    },
    {
        "id": "q12", "topic": "Linked Lists", "difficulty": "Easy",
        "question": "Which linked list variation allows traversal to continue indefinitely in a loop?",
        "options": [
            {"id": "A", "text": "Singly Linked List"},
            {"id": "B", "text": "Doubly Linked List"},
            {"id": "C", "text": "Circular Linked List"},
            {"id": "D", "text": "Linear Linked List"}
        ],
        "correctAnswer": "C",
        "explanation": "In a circular linked list, the last node points back to the head node, creating a continuous loop."
    },

    # Topic 4: Stacks
    {
        "id": "q13", "topic": "Stacks", "difficulty": "Easy",
        "question": "What principle does a Stack data structure follow?",
        "options": [
            {"id": "A", "text": "FIFO (First In First Out)"},
            {"id": "B", "text": "LIFO (Last In First Out)"},
            {"id": "C", "text": "LILO (Last In Last Out)"},
            {"id": "D", "text": "Random Access"}
        ],
        "correctAnswer": "B",
        "explanation": "A stack follows the Last In First Out (LIFO) principle, where the last element added is the first one to be removed."
    },
    {
        "id": "q14", "topic": "Stacks", "difficulty": "Medium",
        "question": "Which of the following is NOT a typical application of a stack?",
        "options": [
            {"id": "A", "text": "Evaluating postfix expressions"},
            {"id": "B", "text": "Undo functionality in text editors"},
            {"id": "C", "text": "Managing function calls (Call Stack)"},
            {"id": "D", "text": "Task scheduling in an operating system"}
        ],
        "correctAnswer": "D",
        "explanation": "Task scheduling typically uses a Queue (or Priority Queue) because tasks are handled in the order they arrive or by priority, not LIFO."
    },
    {
        "id": "q15", "topic": "Stacks", "difficulty": "Hard",
        "question": "How can you implement a Queue using Stacks?",
        "options": [
            {"id": "A", "text": "You cannot implement a Queue using Stacks"},
            {"id": "B", "text": "Using one Stack and recursion"},
            {"id": "C", "text": "Using two Stacks"},
            {"id": "D", "text": "Both B and C are correct"}
        ],
        "correctAnswer": "D",
        "explanation": "A queue can be implemented using two stacks (one for enqueue, one for dequeue). It can also be done with one stack if the implicit call stack (recursion) is used."
    },
    {
        "id": "q16", "topic": "Stacks", "difficulty": "Medium",
        "question": "What is the time complexity of pushing an element onto a stack implemented using a linked list?",
        "options": [
            {"id": "A", "text": "O(1)"},
            {"id": "B", "text": "O(n)"},
            {"id": "C", "text": "O(log n)"},
            {"id": "D", "text": "O(n^2)"}
        ],
        "correctAnswer": "A",
        "explanation": "Pushing onto a stack using a linked list involves inserting a new node at the head, which is an O(1) operation."
    },
    {
        "id": "q17", "topic": "Stacks", "difficulty": "Easy",
        "question": "What operation removes and returns the top element of a stack?",
        "options": [
            {"id": "A", "text": "peek"},
            {"id": "B", "text": "push"},
            {"id": "C", "text": "pop"},
            {"id": "D", "text": "poll"}
        ],
        "correctAnswer": "C",
        "explanation": "The 'pop' operation removes the top element from a stack and returns it."
    },

    # Topic 5: Queues
    {
        "id": "q18", "topic": "Queues", "difficulty": "Easy",
        "question": "What principle does a Queue data structure follow?",
        "options": [
            {"id": "A", "text": "LIFO"},
            {"id": "B", "text": "FIFO"},
            {"id": "C", "text": "FILO"},
            {"id": "D", "text": "Highest Priority First"}
        ],
        "correctAnswer": "B",
        "explanation": "A standard Queue follows the First In First Out (FIFO) principle. The first element added is the first one removed."
    },
    {
        "id": "q19", "topic": "Queues", "difficulty": "Medium",
        "question": "What problem does a Circular Queue solve over a standard linear queue implemented with an array?",
        "options": [
            {"id": "A", "text": "It provides O(1) random access"},
            {"id": "B", "text": "It prevents memory leaks"},
            {"id": "C", "text": "It reuses empty spaces left by dequeued elements"},
            {"id": "D", "text": "It automatically sorts the elements"}
        ],
        "correctAnswer": "C",
        "explanation": "In a linear array-based queue, dequeuing leaves empty spaces at the front that cannot be reused without shifting. A circular queue wraps around to reuse these spaces."
    },
    {
        "id": "q20", "topic": "Queues", "difficulty": "Hard",
        "question": "In a Deque (Double Ended Queue), which of the following operations is NOT O(1) when implemented with a doubly linked list?",
        "options": [
            {"id": "A", "text": "Insert Front"},
            {"id": "B", "text": "Delete Rear"},
            {"id": "C", "text": "Delete Front"},
            {"id": "D", "text": "None of the above (all are O(1))"}
        ],
        "correctAnswer": "D",
        "explanation": "A deque implemented with a doubly linked list allows O(1) insertions and deletions at both the front and the rear."
    },
    {
        "id": "q21", "topic": "Queues", "difficulty": "Medium",
        "question": "Which data structure is typically used to implement a Priority Queue efficiently?",
        "options": [
            {"id": "A", "text": "Array"},
            {"id": "B", "text": "Linked List"},
            {"id": "C", "text": "Binary Heap"},
            {"id": "D", "text": "Stack"}
        ],
        "correctAnswer": "C",
        "explanation": "A Binary Heap provides O(log n) time for insertions and extractions of the min/max element, making it ideal for a Priority Queue."
    },
    {
        "id": "q22", "topic": "Queues", "difficulty": "Easy",
        "question": "Where are elements added in a standard Queue?",
        "options": [
            {"id": "A", "text": "Front"},
            {"id": "B", "text": "Rear (Back)"},
            {"id": "C", "text": "Middle"},
            {"id": "D", "text": "Anywhere"}
        ],
        "correctAnswer": "B",
        "explanation": "In a Queue, elements are enqueued (added) at the rear and dequeued (removed) from the front."
    },

    # Topic 6: Hash Tables
    {
        "id": "q23", "topic": "Hash Tables / Hash Maps", "difficulty": "Easy",
        "question": "What is the average time complexity for a search operation in a well-designed Hash Table?",
        "options": [
            {"id": "A", "text": "O(1)"},
            {"id": "B", "text": "O(log n)"},
            {"id": "C", "text": "O(n)"},
            {"id": "D", "text": "O(n log n)"}
        ],
        "correctAnswer": "A",
        "explanation": "Hash tables offer O(1) average time complexity for search, insert, and delete operations by computing an index directly via a hash function."
    },
    {
        "id": "q24", "topic": "Hash Tables / Hash Maps", "difficulty": "Medium",
        "question": "What is 'collision' in a hash table?",
        "options": [
            {"id": "A", "text": "When two hash tables share the same memory"},
            {"id": "B", "text": "When the hash table runs out of space"},
            {"id": "C", "text": "When two distinct keys produce the same hash index"},
            {"id": "D", "text": "When a key is deleted but still accessible"}
        ],
        "correctAnswer": "C",
        "explanation": "A collision occurs when a hash function maps two different keys to the exact same index in the underlying array."
    },
    {
        "id": "q25", "topic": "Hash Tables / Hash Maps", "difficulty": "Medium",
        "question": "Which collision resolution technique uses a linked list at each table index?",
        "options": [
            {"id": "A", "text": "Linear Probing"},
            {"id": "B", "text": "Quadratic Probing"},
            {"id": "C", "text": "Double Hashing"},
            {"id": "D", "text": "Separate Chaining"}
        ],
        "correctAnswer": "D",
        "explanation": "Separate chaining resolves collisions by storing a linked list (or another structure) at each index. Elements that hash to the same index are added to the list."
    },
    {
        "id": "q26", "topic": "Hash Tables / Hash Maps", "difficulty": "Hard",
        "question": "What is the phenomenon called when elements start forming contiguous blocks in Open Addressing, reducing performance?",
        "options": [
            {"id": "A", "text": "Primary Clustering"},
            {"id": "B", "text": "Secondary Clustering"},
            {"id": "C", "text": "Load Factoring"},
            {"id": "D", "text": "Rehashing"}
        ],
        "correctAnswer": "A",
        "explanation": "Primary clustering happens particularly with linear probing, where adjacent occupied slots merge into large clusters, increasing the search time for empty slots."
    },
    {
        "id": "q27", "topic": "Hash Tables / Hash Maps", "difficulty": "Medium",
        "question": "What triggers 'rehashing' in a hash table?",
        "options": [
            {"id": "A", "text": "When a collision first occurs"},
            {"id": "B", "text": "When the load factor exceeds a certain threshold"},
            {"id": "C", "text": "When an element is deleted"},
            {"id": "D", "text": "Rehashing happens on every insertion"}
        ],
        "correctAnswer": "B",
        "explanation": "When the load factor (ratio of elements to table size) exceeds a threshold (e.g., 0.75), the table is resized and all elements are rehashed to maintain O(1) performance."
    },

    # Topic 7: Sorting Algorithms
    {
        "id": "q28", "topic": "Sorting Algorithms", "difficulty": "Easy",
        "question": "Which sorting algorithm repeatedly compares adjacent elements and swaps them if they are in the wrong order?",
        "options": [
            {"id": "A", "text": "Selection Sort"},
            {"id": "B", "text": "Insertion Sort"},
            {"id": "C", "text": "Bubble Sort"},
            {"id": "D", "text": "Merge Sort"}
        ],
        "correctAnswer": "C",
        "explanation": "Bubble Sort works by repeatedly swapping adjacent elements that are out of order, causing the largest elements to 'bubble' to the top."
    },
    {
        "id": "q29", "topic": "Sorting Algorithms", "difficulty": "Medium",
        "question": "What is the worst-case time complexity of Quick Sort?",
        "options": [
            {"id": "A", "text": "O(n)"},
            {"id": "B", "text": "O(n log n)"},
            {"id": "C", "text": "O(n^2)"},
            {"id": "D", "text": "O(2^n)"}
        ],
        "correctAnswer": "C",
        "explanation": "Quick Sort's worst case is O(n^2), which occurs when the pivot chosen is consistently the smallest or largest element (e.g., array is already sorted and we pick the first/last element)."
    },
    {
        "id": "q30", "topic": "Sorting Algorithms", "difficulty": "Hard",
        "question": "Which of the following sorting algorithms is NOT stable by default?",
        "options": [
            {"id": "A", "text": "Merge Sort"},
            {"id": "B", "text": "Insertion Sort"},
            {"id": "C", "text": "Bubble Sort"},
            {"id": "D", "text": "Quick Sort"}
        ],
        "correctAnswer": "D",
        "explanation": "Quick Sort is generally unstable because the partitioning step can swap identical elements past each other."
    },
    {
        "id": "q31", "topic": "Sorting Algorithms", "difficulty": "Medium",
        "question": "Which sorting algorithm is highly efficient for small datasets and is often used as the base case for more complex algorithms like TimSort?",
        "options": [
            {"id": "A", "text": "Heap Sort"},
            {"id": "B", "text": "Insertion Sort"},
            {"id": "C", "text": "Merge Sort"},
            {"id": "D", "text": "Selection Sort"}
        ],
        "correctAnswer": "B",
        "explanation": "Insertion Sort is very fast for small or nearly sorted arrays and is used under the hood in TimSort (Python/Java's default sort)."
    },
    {
        "id": "q32", "topic": "Sorting Algorithms", "difficulty": "Medium",
        "question": "Merge Sort relies on which algorithmic paradigm?",
        "options": [
            {"id": "A", "text": "Greedy Approach"},
            {"id": "B", "text": "Dynamic Programming"},
            {"id": "C", "text": "Divide and Conquer"},
            {"id": "D", "text": "Backtracking"}
        ],
        "correctAnswer": "C",
        "explanation": "Merge sort divides the array into halves, sorts them recursively, and then merges the sorted halves, which is the definition of Divide and Conquer."
    },

    # Topic 8: Searching Algorithms
    {
        "id": "q33", "topic": "Searching Algorithms", "difficulty": "Easy",
        "question": "Binary Search can only be performed on arrays that are:",
        "options": [
            {"id": "A", "text": "Unsorted"},
            {"id": "B", "text": "Sorted"},
            {"id": "C", "text": "Containing entirely integers"},
            {"id": "D", "text": "Dynamically allocated"}
        ],
        "correctAnswer": "B",
        "explanation": "Binary search works by repeatedly halving the search space, which requires the elements to be in sorted order."
    },
    {
        "id": "q34", "topic": "Searching Algorithms", "difficulty": "Medium",
        "question": "What is the time complexity of Binary Search in the worst case?",
        "options": [
            {"id": "A", "text": "O(1)"},
            {"id": "B", "text": "O(log n)"},
            {"id": "C", "text": "O(n)"},
            {"id": "D", "text": "O(n log n)"}
        ],
        "correctAnswer": "B",
        "explanation": "Because the search space is halved in each step, the maximum number of steps is proportional to the base-2 logarithm of the array size."
    },
    {
        "id": "q35", "topic": "Searching Algorithms", "difficulty": "Easy",
        "question": "What is the time complexity of a Linear Search?",
        "options": [
            {"id": "A", "text": "O(1)"},
            {"id": "B", "text": "O(log n)"},
            {"id": "C", "text": "O(n)"},
            {"id": "D", "text": "O(n^2)"}
        ],
        "correctAnswer": "C",
        "explanation": "Linear search checks each element one by one, taking O(n) time in the worst case if the element is at the end or not present."
    },
    {
        "id": "q36", "topic": "Searching Algorithms", "difficulty": "Hard",
        "question": "If you are using Binary Search to find an element, how should you calculate the middle index to prevent integer overflow in languages like C++ or Java?",
        "options": [
            {"id": "A", "text": "mid = (low + high) / 2"},
            {"id": "B", "text": "mid = low + (high - low) / 2"},
            {"id": "C", "text": "mid = (low * high) / 2"},
            {"id": "D", "text": "mid = high - (low / 2)"}
        ],
        "correctAnswer": "B",
        "explanation": "(low + high) can overflow the maximum integer limit if both are very large. low + (high - low) / 2 prevents this."
    },

    # Topic 9: Recursion
    {
        "id": "q37", "topic": "Recursion", "difficulty": "Easy",
        "question": "Every recursive function must have at least one:",
        "options": [
            {"id": "A", "text": "Global variable"},
            {"id": "B", "text": "For loop"},
            {"id": "C", "text": "Base case"},
            {"id": "D", "text": "Print statement"}
        ],
        "correctAnswer": "C",
        "explanation": "A base case is the condition under which the recursion stops. Without it, the function will call itself infinitely."
    },
    {
        "id": "q38", "topic": "Recursion", "difficulty": "Medium",
        "question": "What happens if a recursive function lacks a base case?",
        "options": [
            {"id": "A", "text": "It returns 0 automatically"},
            {"id": "B", "text": "It executes normally but slower"},
            {"id": "C", "text": "It causes a Stack Overflow error"},
            {"id": "D", "text": "It becomes an iterative function"}
        ],
        "correctAnswer": "C",
        "explanation": "Infinite recursive calls will exhaust the call stack memory, leading to a Stack Overflow Error."
    },
    {
        "id": "q39", "topic": "Recursion", "difficulty": "Medium",
        "question": "Which of the following best describes 'Tail Recursion'?",
        "options": [
            {"id": "A", "text": "When the recursive call is the very first statement"},
            {"id": "B", "text": "When the recursive call is the very last operation in the function"},
            {"id": "C", "text": "When a function calls itself multiple times"},
            {"id": "D", "text": "When two functions call each other"}
        ],
        "correctAnswer": "B",
        "explanation": "Tail recursion occurs when the recursive call is the last action in the function, allowing compilers to optimize away the current stack frame."
    },
    {
        "id": "q40", "topic": "Recursion", "difficulty": "Hard",
        "question": "What is the time complexity of the naive recursive Fibonacci implementation: fib(n) = fib(n-1) + fib(n-2)?",
        "options": [
            {"id": "A", "text": "O(n)"},
            {"id": "B", "text": "O(n log n)"},
            {"id": "C", "text": "O(n^2)"},
            {"id": "D", "text": "O(2^n)"}
        ],
        "correctAnswer": "D",
        "explanation": "The naive recursive approach branches into two calls at each step, leading to an exponential time complexity of roughly O(2^n)."
    },

    # Topic 10: Trees
    {
        "id": "q41", "topic": "Trees", "difficulty": "Easy",
        "question": "In a tree structure, a node without any children is called a:",
        "options": [
            {"id": "A", "text": "Root node"},
            {"id": "B", "text": "Internal node"},
            {"id": "C", "text": "Leaf node"},
            {"id": "D", "text": "Parent node"}
        ],
        "correctAnswer": "C",
        "explanation": "A leaf node is a node with degree 0, meaning it has no children."
    },
    {
        "id": "q42", "topic": "Trees", "difficulty": "Medium",
        "question": "Which tree traversal visits nodes in the order: Left, Root, Right?",
        "options": [
            {"id": "A", "text": "Pre-order"},
            {"id": "B", "text": "In-order"},
            {"id": "C", "text": "Post-order"},
            {"id": "D", "text": "Level-order"}
        ],
        "correctAnswer": "B",
        "explanation": "In-order traversal visits the left subtree, then the root node, and finally the right subtree."
    },
    {
        "id": "q43", "topic": "Trees", "difficulty": "Medium",
        "question": "What is the maximum number of nodes at level 'L' in a binary tree? (assuming root is at level 0)",
        "options": [
            {"id": "A", "text": "L"},
            {"id": "B", "text": "2L"},
            {"id": "C", "text": "2^L"},
            {"id": "D", "text": "2^(L-1)"}
        ],
        "correctAnswer": "C",
        "explanation": "At level 0, there is 2^0=1 node. At level 1, 2^1=2 nodes. At level L, there can be up to 2^L nodes."
    },
    {
        "id": "q44", "topic": "Trees", "difficulty": "Hard",
        "question": "A complete binary tree with n nodes has what height? (assuming root is height 0)",
        "options": [
            {"id": "A", "text": "log_2(n)"},
            {"id": "B", "text": "n/2"},
            {"id": "C", "text": "n - 1"},
            {"id": "D", "text": "log_2(n+1)"}
        ],
        "correctAnswer": "A",
        "explanation": "A complete binary tree is optimally packed. Its height is floor(log2(n))."
    },
    {
        "id": "q45", "topic": "Trees", "difficulty": "Easy",
        "question": "Level-order traversal of a tree is equivalent to which graph algorithm?",
        "options": [
            {"id": "A", "text": "Depth First Search (DFS)"},
            {"id": "B", "text": "Breadth First Search (BFS)"},
            {"id": "C", "text": "Dijkstra's Algorithm"},
            {"id": "D", "text": "Kruskal's Algorithm"}
        ],
        "correctAnswer": "B",
        "explanation": "Level-order traversal visits nodes level by level, exactly identical to BFS."
    },

    # Topic 11: Binary Search Trees (BSTs)
    {
        "id": "q46", "topic": "Binary Search Trees", "difficulty": "Easy",
        "question": "What property defines a Binary Search Tree (BST)?",
        "options": [
            {"id": "A", "text": "All nodes have exactly 2 children"},
            {"id": "B", "text": "Left child < Root < Right child"},
            {"id": "C", "text": "The tree is always perfectly balanced"},
            {"id": "D", "text": "The root is the largest element"}
        ],
        "correctAnswer": "B",
        "explanation": "In a BST, for every node, elements in the left subtree are smaller, and elements in the right subtree are larger."
    },
    {
        "id": "q47", "topic": "Binary Search Trees", "difficulty": "Medium",
        "question": "Which traversal of a BST visits the elements in sorted (ascending) order?",
        "options": [
            {"id": "A", "text": "Pre-order"},
            {"id": "B", "text": "In-order"},
            {"id": "C", "text": "Post-order"},
            {"id": "D", "text": "Level-order"}
        ],
        "correctAnswer": "B",
        "explanation": "Because In-order traversal visits Left, Root, Right, and in a BST Left < Root < Right, it will print elements in sorted order."
    },
    {
        "id": "q48", "topic": "Binary Search Trees", "difficulty": "Medium",
        "question": "What is the worst-case time complexity of searching for an element in a BST?",
        "options": [
            {"id": "A", "text": "O(1)"},
            {"id": "B", "text": "O(log n)"},
            {"id": "C", "text": "O(n)"},
            {"id": "D", "text": "O(n log n)"}
        ],
        "correctAnswer": "C",
        "explanation": "If the BST is skewed (looks like a linked list), searching takes O(n) time. (O(log n) is the average case for balanced trees)."
    },
    {
        "id": "q49", "topic": "Binary Search Trees", "difficulty": "Hard",
        "question": "When deleting a node with two children in a BST, what must you replace it with?",
        "options": [
            {"id": "A", "text": "The root node"},
            {"id": "B", "text": "Its left child"},
            {"id": "C", "text": "The in-order predecessor or in-order successor"},
            {"id": "D", "text": "You cannot delete a node with two children"}
        ],
        "correctAnswer": "C",
        "explanation": "To maintain the BST property, a node with two children is replaced by its in-order successor (smallest in right subtree) or predecessor (largest in left subtree)."
    },
    {
        "id": "q50", "topic": "Binary Search Trees", "difficulty": "Easy",
        "question": "To find the maximum element in a BST, you must traverse:",
        "options": [
            {"id": "A", "text": "As far left as possible"},
            {"id": "B", "text": "As far right as possible"},
            {"id": "C", "text": "To the root"},
            {"id": "D", "text": "Through all leaf nodes"}
        ],
        "correctAnswer": "B",
        "explanation": "In a BST, larger values are always on the right. The maximum value is the rightmost node."
    },

    # Topic 12: Heaps
    {
        "id": "q51", "topic": "Heaps", "difficulty": "Easy",
        "question": "In a Min-Heap, the root node contains:",
        "options": [
            {"id": "A", "text": "The maximum element"},
            {"id": "B", "text": "The minimum element"},
            {"id": "C", "text": "The median element"},
            {"id": "D", "text": "Any element"}
        ],
        "correctAnswer": "B",
        "explanation": "In a Min-Heap, every parent is less than or equal to its children, making the root the absolute minimum element."
    },
    {
        "id": "q52", "topic": "Heaps", "difficulty": "Medium",
        "question": "Heaps are typically implemented using which underlying data structure?",
        "options": [
            {"id": "A", "text": "Linked Lists"},
            {"id": "B", "text": "Arrays"},
            {"id": "C", "text": "Hash Tables"},
            {"id": "D", "text": "Doubly Linked Lists"}
        ],
        "correctAnswer": "B",
        "explanation": "Because heaps are complete binary trees, they can be efficiently represented as arrays where parent/child indices are easily calculable."
    },
    {
        "id": "q53", "topic": "Heaps", "difficulty": "Hard",
        "question": "In an array representation of a 0-indexed binary heap, the left child of a node at index 'i' is located at:",
        "options": [
            {"id": "A", "text": "2*i"},
            {"id": "B", "text": "2*i + 1"},
            {"id": "C", "text": "2*i + 2"},
            {"id": "D", "text": "i / 2"}
        ],
        "correctAnswer": "B",
        "explanation": "For a 0-indexed array, the left child is at 2*i + 1, and the right child is at 2*i + 2."
    },
    {
        "id": "q54", "topic": "Heaps", "difficulty": "Medium",
        "question": "What is the time complexity to insert an element into a Binary Heap?",
        "options": [
            {"id": "A", "text": "O(1)"},
            {"id": "B", "text": "O(log n)"},
            {"id": "C", "text": "O(n)"},
            {"id": "D", "text": "O(n log n)"}
        ],
        "correctAnswer": "B",
        "explanation": "Insertion involves adding the element at the end and 'bubbling up' (heapify-up) which takes time proportional to the height of the tree, O(log n)."
    },

    # Topic 13: Graph Theory
    {
        "id": "q55", "topic": "Graph Theory", "difficulty": "Easy",
        "question": "A graph where edges have a specific direction is called a:",
        "options": [
            {"id": "A", "text": "Undirected Graph"},
            {"id": "B", "text": "Weighted Graph"},
            {"id": "C", "text": "Directed Graph (Digraph)"},
            {"id": "D", "text": "Acyclic Graph"}
        ],
        "correctAnswer": "C",
        "explanation": "In a directed graph, edges have arrows indicating the direction of traversal from one vertex to another."
    },
    {
        "id": "q56", "topic": "Graph Theory", "difficulty": "Medium",
        "question": "Which graph representation is most space-efficient for sparse graphs?",
        "options": [
            {"id": "A", "text": "Adjacency Matrix"},
            {"id": "B", "text": "Adjacency List"},
            {"id": "C", "text": "Incidence Matrix"},
            {"id": "D", "text": "Edge Matrix"}
        ],
        "correctAnswer": "B",
        "explanation": "An Adjacency List only stores existing edges, taking O(V+E) space, whereas a Matrix takes O(V^2) regardless of edge count."
    },
    {
        "id": "q57", "topic": "Graph Theory", "difficulty": "Hard",
        "question": "A complete graph with N vertices has how many edges?",
        "options": [
            {"id": "A", "text": "N"},
            {"id": "B", "text": "N(N-1) / 2"},
            {"id": "C", "text": "N^2"},
            {"id": "D", "text": "N^2 / 2"}
        ],
        "correctAnswer": "B",
        "explanation": "In a complete undirected graph, every vertex connects to every other vertex. The number of edges is the combination of N choose 2: N(N-1)/2."
    },
    {
        "id": "q58", "topic": "Graph Theory", "difficulty": "Medium",
        "question": "What defines a simple graph?",
        "options": [
            {"id": "A", "text": "It has no cycles"},
            {"id": "B", "text": "It is connected"},
            {"id": "C", "text": "It has no self-loops and no multiple edges between the same vertices"},
            {"id": "D", "text": "It only has one component"}
        ],
        "correctAnswer": "C",
        "explanation": "A simple graph is strictly defined as an unweighted, undirected graph without self-loops or multi-edges."
    },

    # Topic 14: BFS
    {
        "id": "q59", "topic": "BFS", "difficulty": "Easy",
        "question": "Which data structure is primarily used to implement Breadth-First Search (BFS)?",
        "options": [
            {"id": "A", "text": "Stack"},
            {"id": "B", "text": "Queue"},
            {"id": "C", "text": "Priority Queue"},
            {"id": "D", "text": "Hash Table"}
        ],
        "correctAnswer": "B",
        "explanation": "BFS explores nodes layer by layer, which perfectly aligns with the FIFO properties of a Queue."
    },
    {
        "id": "q60", "topic": "BFS", "difficulty": "Medium",
        "question": "What is the time complexity of BFS on a graph represented using an adjacency list?",
        "options": [
            {"id": "A", "text": "O(V)"},
            {"id": "B", "text": "O(E)"},
            {"id": "C", "text": "O(V + E)"},
            {"id": "D", "text": "O(V^2)"}
        ],
        "correctAnswer": "C",
        "explanation": "In an adjacency list, BFS visits every vertex once and explores every edge once, yielding O(V + E) time."
    },
    {
        "id": "q61", "topic": "BFS", "difficulty": "Hard",
        "question": "BFS is guaranteed to find the shortest path between two nodes in what type of graph?",
        "options": [
            {"id": "A", "text": "Weighted graphs with negative edges"},
            {"id": "B", "text": "Any weighted graph"},
            {"id": "C", "text": "Unweighted graphs"},
            {"id": "D", "text": "Directed Acyclic Graphs (DAGs) only"}
        ],
        "correctAnswer": "C",
        "explanation": "BFS visits nodes level by level. In an unweighted graph, the number of edges represents distance, so the first time a node is reached is guaranteed to be the shortest path."
    },
    {
        "id": "q62", "topic": "BFS", "difficulty": "Medium",
        "question": "Which of these is a valid application of BFS?",
        "options": [
            {"id": "A", "text": "Finding connected components in an undirected graph"},
            {"id": "B", "text": "Finding the shortest path in a maze"},
            {"id": "C", "text": "Web crawling"},
            {"id": "D", "text": "All of the above"}
        ],
        "correctAnswer": "D",
        "explanation": "BFS is highly versatile and is used for all these applications because it explores outwards level-by-level."
    },

    # Topic 15: DFS
    {
        "id": "q63", "topic": "DFS", "difficulty": "Easy",
        "question": "Which data structure is naturally used by Depth-First Search (DFS)?",
        "options": [
            {"id": "A", "text": "Queue"},
            {"id": "B", "text": "Stack"},
            {"id": "C", "text": "Binary Search Tree"},
            {"id": "D", "text": "Heap"}
        ],
        "correctAnswer": "B",
        "explanation": "DFS explores as deep as possible before backtracking. This LIFO behavior matches a Stack (either explicit or implicit via recursion)."
    },
    {
        "id": "q64", "topic": "DFS", "difficulty": "Medium",
        "question": "What is the time complexity of DFS using an Adjacency Matrix?",
        "options": [
            {"id": "A", "text": "O(V + E)"},
            {"id": "B", "text": "O(E^2)"},
            {"id": "C", "text": "O(V^2)"},
            {"id": "D", "text": "O(V)"}
        ],
        "correctAnswer": "C",
        "explanation": "With an adjacency matrix, we must scan an entire row of size V for every vertex to find its neighbors, resulting in O(V * V) = O(V^2)."
    },
    {
        "id": "q65", "topic": "DFS", "difficulty": "Hard",
        "question": "Which of the following problems can be efficiently solved using DFS but NOT standard BFS?",
        "options": [
            {"id": "A", "text": "Finding the shortest path in an unweighted graph"},
            {"id": "B", "text": "Topological Sorting of a DAG"},
            {"id": "C", "text": "Finding the connected components"},
            {"id": "D", "text": "Bipartite graph checking"}
        ],
        "correctAnswer": "B",
        "explanation": "Topological sort is naturally implemented using a post-order traversal of DFS (or Kahn's algorithm using indegrees, which behaves like BFS, but pure DFS is the classic approach)."
    },
    {
        "id": "q66", "topic": "DFS", "difficulty": "Easy",
        "question": "During a DFS traversal of a graph, what is needed to prevent infinite loops?",
        "options": [
            {"id": "A", "text": "A counter variable"},
            {"id": "B", "text": "A 'visited' array or set"},
            {"id": "C", "text": "A priority queue"},
            {"id": "D", "text": "A sorting step"}
        ],
        "correctAnswer": "B",
        "explanation": "Graphs can contain cycles. We must keep track of visited nodes to avoid exploring the same nodes endlessly."
    },

    # Topic 16: Shortest Path Algorithms
    {
        "id": "q67", "topic": "Shortest Path Algorithms", "difficulty": "Easy",
        "question": "Dijkstra's Algorithm is used to solve which problem?",
        "options": [
            {"id": "A", "text": "All-pairs shortest path"},
            {"id": "B", "text": "Single-source shortest path"},
            {"id": "C", "text": "Minimum Spanning Tree"},
            {"id": "D", "text": "Maximum Flow"}
        ],
        "correctAnswer": "B",
        "explanation": "Dijkstra finds the shortest path from a single source node to all other reachable nodes in a graph."
    },
    {
        "id": "q68", "topic": "Shortest Path Algorithms", "difficulty": "Medium",
        "question": "Dijkstra's algorithm fails if the graph contains:",
        "options": [
            {"id": "A", "text": "Cycles"},
            {"id": "B", "text": "Negative edge weights"},
            {"id": "C", "text": "Directed edges"},
            {"id": "D", "text": "Multiple components"}
        ],
        "correctAnswer": "B",
        "explanation": "Dijkstra assumes that once a node is processed, its shortest distance is finalized. Negative weights break this greedy assumption. Bellman-Ford should be used instead."
    },
    {
        "id": "q69", "topic": "Shortest Path Algorithms", "difficulty": "Hard",
        "question": "What is the time complexity of Dijkstra's algorithm implemented with a Min-Priority Queue (using a Binary Heap) and Adjacency List?",
        "options": [
            {"id": "A", "text": "O(V^2)"},
            {"id": "B", "text": "O(E + V log V)"},
            {"id": "C", "text": "O((V + E) log V)"},
            {"id": "D", "text": "O(V + E)"}
        ],
        "correctAnswer": "C",
        "explanation": "Each vertex and edge is pushed/popped from the heap. Heap operations take O(log V), yielding O((V+E) log V)."
    },
    {
        "id": "q70", "topic": "Shortest Path Algorithms", "difficulty": "Medium",
        "question": "Which algorithm computes the shortest paths between all pairs of vertices?",
        "options": [
            {"id": "A", "text": "Dijkstra's Algorithm"},
            {"id": "B", "text": "Bellman-Ford Algorithm"},
            {"id": "C", "text": "Floyd-Warshall Algorithm"},
            {"id": "D", "text": "Kruskal's Algorithm"}
        ],
        "correctAnswer": "C",
        "explanation": "Floyd-Warshall is a Dynamic Programming algorithm that finds shortest paths between all pairs in O(V^3) time."
    },

    # Topic 17: Minimum Spanning Trees
    {
        "id": "q71", "topic": "Minimum Spanning Trees", "difficulty": "Easy",
        "question": "A Minimum Spanning Tree (MST) for a graph with V vertices will always have exactly how many edges?",
        "options": [
            {"id": "A", "text": "V"},
            {"id": "B", "text": "V - 1"},
            {"id": "C", "text": "V + 1"},
            {"id": "D", "text": "Depends on the graph"}
        ],
        "correctAnswer": "B",
        "explanation": "Any tree spanning V vertices must contain exactly V-1 edges to be connected and acyclic."
    },
    {
        "id": "q72", "topic": "Minimum Spanning Trees", "difficulty": "Medium",
        "question": "Which algorithm builds the MST by sorting all edges and adding them one by one if they don't form a cycle?",
        "options": [
            {"id": "A", "text": "Prim's Algorithm"},
            {"id": "B", "text": "Kruskal's Algorithm"},
            {"id": "C", "text": "Dijkstra's Algorithm"},
            {"id": "D", "text": "Floyd-Warshall"}
        ],
        "correctAnswer": "B",
        "explanation": "Kruskal's algorithm uses a greedy approach by sorting edges and using a Disjoint Set (Union-Find) to detect cycles."
    },
    {
        "id": "q73", "topic": "Minimum Spanning Trees", "difficulty": "Medium",
        "question": "Prim's algorithm builds the MST by:",
        "options": [
            {"id": "A", "text": "Sorting all edges globally"},
            {"id": "B", "text": "Growing a single tree starting from an arbitrary vertex"},
            {"id": "C", "text": "Removing the heaviest edges first"},
            {"id": "D", "text": "Finding the shortest path between two specific vertices"}
        ],
        "correctAnswer": "B",
        "explanation": "Prim's algorithm maintains a single growing MST and at each step adds the cheapest edge connecting a tree vertex to a non-tree vertex."
    },
    {
        "id": "q74", "topic": "Minimum Spanning Trees", "difficulty": "Hard",
        "question": "To efficiently detect cycles in Kruskal's algorithm, which data structure is strictly used?",
        "options": [
            {"id": "A", "text": "Priority Queue"},
            {"id": "B", "text": "Hash Map"},
            {"id": "C", "text": "Disjoint Set (Union-Find)"},
            {"id": "D", "text": "Stack"}
        ],
        "correctAnswer": "C",
        "explanation": "Union-Find helps group vertices into connected components. If two vertices of an edge belong to the same set, adding the edge would form a cycle."
    },

    # Topic 18: Greedy Algorithms
    {
        "id": "q75", "topic": "Greedy Algorithms", "difficulty": "Easy",
        "question": "A Greedy Algorithm works by:",
        "options": [
            {"id": "A", "text": "Making the locally optimal choice at each step"},
            {"id": "B", "text": "Solving subproblems recursively"},
            {"id": "C", "text": "Exploring all possible paths"},
            {"id": "D", "text": "Randomly guessing the answer"}
        ],
        "correctAnswer": "A",
        "explanation": "Greedy algorithms build up a solution piece by piece, always choosing the next piece that offers the most immediate benefit."
    },
    {
        "id": "q76", "topic": "Greedy Algorithms", "difficulty": "Medium",
        "question": "Which problem can be optimally solved using a Greedy Algorithm?",
        "options": [
            {"id": "A", "text": "0/1 Knapsack Problem"},
            {"id": "B", "text": "Fractional Knapsack Problem"},
            {"id": "C", "text": "Longest Common Subsequence"},
            {"id": "D", "text": "Travelling Salesman Problem"}
        ],
        "correctAnswer": "B",
        "explanation": "The Fractional Knapsack problem allows taking parts of an item, so a greedy choice based on highest value/weight ratio works perfectly. 0/1 Knapsack requires Dynamic Programming."
    },
    {
        "id": "q77", "topic": "Greedy Algorithms", "difficulty": "Hard",
        "question": "Huffman Coding uses a greedy strategy to:",
        "options": [
            {"id": "A", "text": "Find shortest paths"},
            {"id": "B", "text": "Sort an array"},
            {"id": "C", "text": "Create an optimal prefix code for data compression"},
            {"id": "D", "text": "Find the minimum spanning tree"}
        ],
        "correctAnswer": "C",
        "explanation": "Huffman coding builds a tree by repeatedly combining the two least frequent characters, ensuring the most frequent characters have the shortest codes."
    },
    {
        "id": "q78", "topic": "Greedy Algorithms", "difficulty": "Medium",
        "question": "A problem can be solved by a greedy algorithm if it exhibits:",
        "options": [
            {"id": "A", "text": "Overlapping subproblems"},
            {"id": "B", "text": "The Greedy Choice Property and Optimal Substructure"},
            {"id": "C", "text": "Exponential growth"},
            {"id": "D", "text": "Negative edge weights"}
        ],
        "correctAnswer": "B",
        "explanation": "For greedy to yield a globally optimal solution, the problem must have optimal substructure and the greedy choice property (a local optimum leads to a global optimum)."
    },

    # Topic 19: Divide and Conquer
    {
        "id": "q79", "topic": "Divide and Conquer", "difficulty": "Easy",
        "question": "The Divide and Conquer paradigm consists of three steps. Which is NOT one of them?",
        "options": [
            {"id": "A", "text": "Divide"},
            {"id": "B", "text": "Conquer"},
            {"id": "C", "text": "Combine"},
            {"id": "D", "text": "Iterate"}
        ],
        "correctAnswer": "D",
        "explanation": "The three steps are: Divide the problem into subproblems, Conquer by solving them recursively, and Combine the solutions."
    },
    {
        "id": "q80", "topic": "Divide and Conquer", "difficulty": "Medium",
        "question": "Which sorting algorithm is a classic example of Divide and Conquer?",
        "options": [
            {"id": "A", "text": "Insertion Sort"},
            {"id": "B", "text": "Merge Sort"},
            {"id": "C", "text": "Bubble Sort"},
            {"id": "D", "text": "Selection Sort"}
        ],
        "correctAnswer": "B",
        "explanation": "Merge sort divides the array in half, recursively sorts each half, and combines (merges) them."
    },
    {
        "id": "q81", "topic": "Divide and Conquer", "difficulty": "Hard",
        "question": "The Master Theorem provides a way to:",
        "options": [
            {"id": "A", "text": "Find the maximum subarray sum"},
            {"id": "B", "text": "Determine the time complexity of Divide and Conquer recurrences"},
            {"id": "C", "text": "Prove that P = NP"},
            {"id": "D", "text": "Sort elements in linear time"}
        ],
        "correctAnswer": "B",
        "explanation": "The Master Theorem gives a direct formula to solve recurrence relations of the form T(n) = a*T(n/b) + f(n)."
    },
    {
        "id": "q82", "topic": "Divide and Conquer", "difficulty": "Medium",
        "question": "Binary Search is an example of a Decrease and Conquer algorithm, which is a variation of Divide and Conquer. Why?",
        "options": [
            {"id": "A", "text": "It divides the problem but only conquers one half"},
            {"id": "B", "text": "It solves the problem twice"},
            {"id": "C", "text": "It uses two pointers"},
            {"id": "D", "text": "It requires dynamic programming"}
        ],
        "correctAnswer": "A",
        "explanation": "Binary search discards half the search space entirely, meaning it reduces the problem size rather than solving both divided parts."
    },

    # Topic 20: Dynamic Programming
    {
        "id": "q83", "topic": "Dynamic Programming", "difficulty": "Easy",
        "question": "What is the primary difference between Dynamic Programming and simple Recursion?",
        "options": [
            {"id": "A", "text": "DP uses loops, recursion does not"},
            {"id": "B", "text": "DP stores the results of overlapping subproblems to avoid redundant work"},
            {"id": "C", "text": "Recursion is faster"},
            {"id": "D", "text": "DP only works on arrays"}
        ],
        "correctAnswer": "B",
        "explanation": "DP optimizes recursion by saving previously computed results (memoization or tabulation) for overlapping subproblems."
    },
    {
        "id": "q84", "topic": "Dynamic Programming", "difficulty": "Medium",
        "question": "Which two properties must a problem have to be solved using Dynamic Programming?",
        "options": [
            {"id": "A", "text": "Overlapping Subproblems and Optimal Substructure"},
            {"id": "B", "text": "Greedy Choice and Recursive nature"},
            {"id": "C", "text": "Sorted input and finite states"},
            {"id": "D", "text": "Graph representation and non-negative weights"}
        ],
        "correctAnswer": "A",
        "explanation": "Optimal substructure ensures the global solution can be built from optimal local solutions. Overlapping subproblems ensure memoization provides an efficiency gain."
    },
    {
        "id": "q85", "topic": "Dynamic Programming", "difficulty": "Hard",
        "question": "What is 'Memoization' in the context of DP?",
        "options": [
            {"id": "A", "text": "A bottom-up tabular approach"},
            {"id": "B", "text": "A top-down approach where you cache the results of recursive function calls"},
            {"id": "C", "text": "Allocating memory for variables"},
            {"id": "D", "text": "Forgetting unused variables to free memory"}
        ],
        "correctAnswer": "B",
        "explanation": "Memoization involves caching the return values of expensive recursive calls so that when the same inputs occur again, the cached value is returned."
    },
    {
        "id": "q86", "topic": "Dynamic Programming", "difficulty": "Medium",
        "question": "Which of these famous problems is typically solved using Dynamic Programming?",
        "options": [
            {"id": "A", "text": "Binary Search"},
            {"id": "B", "text": "Longest Common Subsequence (LCS)"},
            {"id": "C", "text": "Quick Sort"},
            {"id": "D", "text": "Breadth First Search"}
        ],
        "correctAnswer": "B",
        "explanation": "LCS has overlapping subproblems and optimal substructure, making it a classic DP problem."
    },
    {
        "id": "q87", "topic": "Dynamic Programming", "difficulty": "Medium",
        "question": "What is 'Tabulation' in the context of DP?",
        "options": [
            {"id": "A", "text": "A top-down recursive approach"},
            {"id": "B", "text": "A bottom-up approach that builds a table of solutions from the base cases"},
            {"id": "C", "text": "Converting tabs to spaces in code"},
            {"id": "D", "text": "Drawing a matrix representation of a graph"}
        ],
        "correctAnswer": "B",
        "explanation": "Tabulation iteratively fills out an array (or table) starting from the base cases up to the final solution, avoiding recursion overhead."
    },

    # Topic 21: Advanced Topics (AVL, Tries, Union-Find, Topological Sort)
    {
        "id": "q88", "topic": "Advanced Topics", "difficulty": "Easy",
        "question": "What kind of data structure is a Trie?",
        "options": [
            {"id": "A", "text": "A balanced binary search tree"},
            {"id": "B", "text": "A graph for finding shortest paths"},
            {"id": "C", "text": "A tree-like data structure used for storing strings/prefixes"},
            {"id": "D", "text": "A double-ended queue"}
        ],
        "correctAnswer": "C",
        "explanation": "A Trie (or Prefix Tree) is specifically designed for fast string retrieval and prefix matching, like in auto-complete features."
    },
    {
        "id": "q89", "topic": "Advanced Topics", "difficulty": "Medium",
        "question": "What is the defining property of an AVL Tree?",
        "options": [
            {"id": "A", "text": "It only stores integers"},
            {"id": "B", "text": "The heights of the left and right subtrees of any node differ by at most 1"},
            {"id": "C", "text": "Every node has a color (Red or Black)"},
            {"id": "D", "text": "It can have up to B children"}
        ],
        "correctAnswer": "B",
        "explanation": "An AVL tree is a self-balancing binary search tree where the balance factor (height of left minus height of right) is restricted to -1, 0, or 1."
    },
    {
        "id": "q90", "topic": "Advanced Topics", "difficulty": "Hard",
        "question": "In the Union-Find (Disjoint Set) data structure, what optimization flattens the structure of the tree during a Find operation?",
        "options": [
            {"id": "A", "text": "Union by Rank"},
            {"id": "B", "text": "Path Compression"},
            {"id": "C", "text": "Memoization"},
            {"id": "D", "text": "Tree Rotations"}
        ],
        "correctAnswer": "B",
        "explanation": "Path compression ensures that every node visited during a Find operation is connected directly to the root, drastically reducing future find times."
    },
    {
        "id": "q91", "topic": "Advanced Topics", "difficulty": "Medium",
        "question": "Topological Sorting can ONLY be performed on what type of graph?",
        "options": [
            {"id": "A", "text": "Undirected Graphs"},
            {"id": "B", "text": "Directed Acyclic Graphs (DAGs)"},
            {"id": "C", "text": "Complete Graphs"},
            {"id": "D", "text": "Bipartite Graphs"}
        ],
        "correctAnswer": "B",
        "explanation": "Topological sorting provides a linear ordering of vertices such that for every directed edge U->V, U comes before V. Cycles make this impossible."
    },
    {
        "id": "q92", "topic": "Advanced Topics", "difficulty": "Hard",
        "question": "When balancing an AVL tree, if a node becomes unbalanced due to an insertion in the right subtree of its left child, what rotation is required?",
        "options": [
            {"id": "A", "text": "Single Right Rotation"},
            {"id": "B", "text": "Single Left Rotation"},
            {"id": "C", "text": "Left-Right (Double) Rotation"},
            {"id": "D", "text": "Right-Left (Double) Rotation"}
        ],
        "correctAnswer": "C",
        "explanation": "This is the Left-Right case. It requires a Left rotation on the left child, followed by a Right rotation on the unbalanced node."
    },

    # Additional Questions to reach exactly 100
    {
        "id": "q93", "topic": "Algorithm Analysis", "difficulty": "Easy",
        "question": "An algorithm takes O(1) time. This means:",
        "options": [
            {"id": "A", "text": "It executes in exactly 1 second"},
            {"id": "B", "text": "Its execution time is constant and independent of the input size"},
            {"id": "C", "text": "It requires only 1 variable"},
            {"id": "D", "text": "It is an iterative algorithm"}
        ],
        "correctAnswer": "B",
        "explanation": "O(1) means the runtime does not grow as the input size n grows. It takes a constant number of operations."
    },
    {
        "id": "q94", "topic": "Linked Lists", "difficulty": "Medium",
        "question": "How do you reverse a singly linked list in-place?",
        "options": [
            {"id": "A", "text": "By swapping values between nodes"},
            {"id": "B", "text": "By using a Stack"},
            {"id": "C", "text": "By reversing the pointers while keeping track of previous, current, and next nodes"},
            {"id": "D", "text": "By converting it to an array first"}
        ],
        "correctAnswer": "C",
        "explanation": "The optimal O(n) time, O(1) space method involves reversing the 'next' pointers iteratively using three variables: prev, curr, next."
    },
    {
        "id": "q95", "topic": "Sorting Algorithms", "difficulty": "Easy",
        "question": "Which algorithm is generally considered the fastest comparison-based sort in practice for large data?",
        "options": [
            {"id": "A", "text": "Bubble Sort"},
            {"id": "B", "text": "Quick Sort"},
            {"id": "C", "text": "Insertion Sort"},
            {"id": "D", "text": "Selection Sort"}
        ],
        "correctAnswer": "B",
        "explanation": "Quick Sort has good cache locality and a small constant factor, making its average O(n log n) very fast in practice."
    },
    {
        "id": "q96", "topic": "Trees", "difficulty": "Hard",
        "question": "What is the time complexity to find the Lowest Common Ancestor (LCA) in a Binary Search Tree?",
        "options": [
            {"id": "A", "text": "O(1)"},
            {"id": "B", "text": "O(h) where h is the height of the tree"},
            {"id": "C", "text": "O(n)"},
            {"id": "D", "text": "O(n log n)"}
        ],
        "correctAnswer": "B",
        "explanation": "By leveraging the BST property, we just traverse down the tree. The first node we encounter whose value lies between the two targets is the LCA. This takes O(h) time."
    },
    {
        "id": "q97", "topic": "Stacks", "difficulty": "Medium",
        "question": "A stack is useful for verifying balanced parentheses because:",
        "options": [
            {"id": "A", "text": "It can store large strings"},
            {"id": "B", "text": "It processes elements FIFO"},
            {"id": "C", "text": "The most recently opened parenthesis must be closed first (LIFO)"},
            {"id": "D", "text": "It provides random access"}
        ],
        "correctAnswer": "C",
        "explanation": "Parentheses must be closed in the reverse order they were opened. The LIFO nature of a stack perfectly models this requirement."
    },
    {
        "id": "q98", "topic": "Hash Tables / Hash Maps", "difficulty": "Hard",
        "question": "A poor hash function can cause a hash table to degrade to which data structure in terms of performance?",
        "options": [
            {"id": "A", "text": "Binary Search Tree"},
            {"id": "B", "text": "Array"},
            {"id": "C", "text": "Linked List"},
            {"id": "D", "text": "Heap"}
        ],
        "correctAnswer": "C",
        "explanation": "If all elements hash to the same index (severe collision), they are stored in the same bucket (e.g., a linked list). Search time degrades to O(n)."
    },
    {
        "id": "q99", "topic": "Graph Theory", "difficulty": "Easy",
        "question": "What is the 'degree' of a vertex in an undirected graph?",
        "options": [
            {"id": "A", "text": "The number of edges connected to it"},
            {"id": "B", "text": "The distance to the root"},
            {"id": "C", "text": "Its weight value"},
            {"id": "D", "text": "The number of paths through it"}
        ],
        "correctAnswer": "A",
        "explanation": "The degree of a vertex is exactly the number of incident edges."
    },
    {
        "id": "q100", "topic": "Advanced Topics", "difficulty": "Hard",
        "question": "Trie operations (insert, search) generally take time proportional to:",
        "options": [
            {"id": "A", "text": "O(1)"},
            {"id": "B", "text": "O(N) where N is number of words in the Trie"},
            {"id": "C", "text": "O(L) where L is the length of the word"},
            {"id": "D", "text": "O(log N)"}
        ],
        "correctAnswer": "C",
        "explanation": "To insert or search for a word of length L in a Trie, you step through L nodes. Thus, the time complexity is bounded by the word's length, independent of total words."
    }
]

# Ensure we have exactly 100 questions. If less, we duplicate/add dummies, if more, we truncate.
# I wrote exactly 100 questions above in this code string. Let's verify.
print("Total questions in script:", len(questions))

notes_data = {
    "notes": [
        {
            "topic": "Algorithm Analysis",
            "definitions": [
                "Big O (O): Upper bound on time complexity.",
                "Big Omega (Ω): Lower bound.",
                "Big Theta (Θ): Tight bound (both upper and lower).",
                "Time Complexity: How runtime scales with input size.",
                "Space Complexity: How memory usage scales with input size."
            ],
            "important": [
                "Always drop constants and lower-order terms when determining Big O.",
                "O(1) < O(log n) < O(n) < O(n log n) < O(n^2) < O(2^n) < O(n!)"
            ],
            "formulas": ["If f(n) = 3n^2 + 2n + 1, then f(n) ∈ O(n^2)"],
            "traps": ["Confusing worst-case time with average-case time. Always clarify which bound is requested."]
        },
        {
            "topic": "Arrays & Linked Lists",
            "definitions": [
                "Array: Contiguous block of memory.",
                "Linked List: Nodes connected by pointers, non-contiguous memory."
            ],
            "important": [
                "Array gives O(1) access but O(n) insertion/deletion.",
                "Linked List gives O(1) insertion/deletion (if pointer is known) but O(n) access."
            ],
            "traps": ["Forgetting null pointer checks in Linked Lists."]
        },
        {
            "topic": "Stacks & Queues",
            "definitions": [
                "Stack: LIFO (Last In First Out). Think of a stack of plates.",
                "Queue: FIFO (First In First Out). Think of a line at a store."
            ],
            "important": [
                "Stack operations: push(), pop(), peek().",
                "Queue operations: enqueue(), dequeue(), front()."
            ],
            "traps": ["Stack Overflow when implementing via recursion.", "Using wrong structure for Breadth-First (needs Queue) vs Depth-First (needs Stack)."]
        },
        {
            "topic": "Hash Tables",
            "definitions": [
                "Hash Function: Maps a key to an integer index.",
                "Collision: When two keys map to the same index."
            ],
            "important": [
                "Average case O(1) for search/insert/delete.",
                "Collision handling: Chaining (Linked Lists) or Open Addressing (Probing)."
            ],
            "traps": ["Assuming Hash Tables are always O(1) - worst case is O(n) if all elements collide."]
        },
        {
            "topic": "Trees & BSTs",
            "definitions": [
                "Binary Tree: Each node has at most 2 children.",
                "BST: Left child < Root < Right child."
            ],
            "important": [
                "Traversals: In-order, Pre-order, Post-order.",
                "In-order traversal of BST gives sorted elements."
            ],
            "formulas": ["Max nodes at level L: 2^L", "Height of complete tree: floor(log2(n))"],
            "traps": ["Assuming a BST is balanced. A skewed BST has O(n) search time."]
        },
        {
            "topic": "Graph Theory",
            "definitions": [
                "Graph: Vertices (nodes) connected by Edges.",
                "Directed vs Undirected: Edges have direction or not.",
                "Weighted: Edges have a cost."
            ],
            "important": [
                "Representations: Adjacency Matrix (dense graphs) vs Adjacency List (sparse graphs)."
            ],
            "traps": ["Forgetting to maintain a 'visited' set during traversal, leading to infinite loops."]
        },
        {
            "topic": "Sorting Algorithms",
            "definitions": [
                "Stable Sort: Maintains relative order of equal elements."
            ],
            "important": [
                "Quick Sort: O(n log n) average, O(n^2) worst. Unstable.",
                "Merge Sort: O(n log n) always. Stable. Takes O(n) space."
            ],
            "traps": ["Choosing Bubble sort for large datasets."]
        }
    ],
    "cheatSheet": [
        {"name": "Array Access", "avgTime": "O(1)", "avgTimeClass": "o1", "worstTime": "O(1)", "worstTimeClass": "o1", "space": "O(n)", "spaceClass": "on"},
        {"name": "Array Insert", "avgTime": "O(n)", "avgTimeClass": "on", "worstTime": "O(n)", "worstTimeClass": "on", "space": "O(n)", "spaceClass": "on"},
        {"name": "Linked List Search", "avgTime": "O(n)", "avgTimeClass": "on", "worstTime": "O(n)", "worstTimeClass": "on", "space": "O(n)", "spaceClass": "on"},
        {"name": "Linked List Insert (at known node)", "avgTime": "O(1)", "avgTimeClass": "o1", "worstTime": "O(1)", "worstTimeClass": "o1", "space": "O(n)", "spaceClass": "on"},
        {"name": "Stack Push/Pop", "avgTime": "O(1)", "avgTimeClass": "o1", "worstTime": "O(1)", "worstTimeClass": "o1", "space": "O(n)", "spaceClass": "on"},
        {"name": "Queue Enqueue/Dequeue", "avgTime": "O(1)", "avgTimeClass": "o1", "worstTime": "O(1)", "worstTimeClass": "o1", "space": "O(n)", "spaceClass": "on"},
        {"name": "Hash Table Search", "avgTime": "O(1)", "avgTimeClass": "o1", "worstTime": "O(n)", "worstTimeClass": "on", "space": "O(n)", "spaceClass": "on"},
        {"name": "BST Search", "avgTime": "O(log n)", "avgTimeClass": "ologn", "worstTime": "O(n)", "worstTimeClass": "on", "space": "O(n)", "spaceClass": "on"},
        {"name": "AVL Tree Search", "avgTime": "O(log n)", "avgTimeClass": "ologn", "worstTime": "O(log n)", "worstTimeClass": "ologn", "space": "O(n)", "spaceClass": "on"},
        {"name": "Heap Insert/Extract Max", "avgTime": "O(log n)", "avgTimeClass": "ologn", "worstTime": "O(log n)", "worstTimeClass": "ologn", "space": "O(n)", "spaceClass": "on"},
        {"name": "Merge Sort", "avgTime": "O(n log n)", "avgTimeClass": "onlogn", "worstTime": "O(n log n)", "worstTimeClass": "onlogn", "space": "O(n)", "spaceClass": "on"},
        {"name": "Quick Sort", "avgTime": "O(n log n)", "avgTimeClass": "onlogn", "worstTime": "O(n^2)", "worstTimeClass": "on2", "space": "O(log n)", "spaceClass": "ologn"},
        {"name": "BFS / DFS", "avgTime": "O(V+E)", "avgTimeClass": "on", "worstTime": "O(V+E)", "worstTimeClass": "on", "space": "O(V)", "spaceClass": "on"},
        {"name": "Dijkstra's (Min-Heap)", "avgTime": "O((V+E)log V)", "avgTimeClass": "onlogn", "worstTime": "O((V+E)log V)", "worstTimeClass": "onlogn", "space": "O(V)", "spaceClass": "on"}
    ]
}

with open(r'c:\Users\HYPER\Desktop\pexilly\dsa-exam-master\data\questions.json', 'w', encoding='utf-8') as f:
    json.dump(questions, f, indent=4)

with open(r'c:\Users\HYPER\Desktop\pexilly\dsa-exam-master\data\notes.json', 'w', encoding='utf-8') as f:
    json.dump(notes_data, f, indent=4)

print("Data generated successfully.")
