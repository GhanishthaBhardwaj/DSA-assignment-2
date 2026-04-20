import sys

# ------------------ TASK 1: DYNAMIC ARRAY ------------------
class DynamicArray:
    def __init__(self, initial_capacity=2):
        self.size = 0
        self.capacity = initial_capacity
        self.storage = [None] * initial_capacity

    def append(self, value):
        # Resize when array is full
        if self.size == self.capacity:
            print(f"[Resize]: {self.capacity} -> {self.capacity * 2}")
            new_storage = [None] * (self.capacity * 2)
            new_storage[:self.size] = self.storage
            self.storage = new_storage
            self.capacity *= 2

        self.storage[self.size] = value
        self.size += 1

    def pop(self):
        if self.size == 0:
            return None
        self.size -= 1
        return self.storage[self.size]

    def __str__(self):
        return f"Array: {self.storage[:self.size]} (Size: {self.size}, Cap: {self.capacity})"


# ------------------ TASK 2: LINKED LISTS ------------------
class Node:
    def __init__(self, value, next_node=None):
        self.data = value
        self.next = next_node


class DNode:
    def __init__(self, value, next_node=None, prev_node=None):
        self.data = value
        self.next = next_node
        self.prev = prev_node


class SinglyLinkedList:
    def __init__(self):
        self.head = None

    def insert_at_beginning(self, value):
        self.head = Node(value, self.head)

    def insert_at_end(self, value):
        if not self.head:
            self.head = Node(value)
            return

        current = self.head
        while current.next:
            current = current.next

        current.next = Node(value)

    def delete_by_value(self, value):
        current = self.head
        previous = None

        while current and current.data != value:
            previous = current
            current = current.next

        if current:
            if previous:
                previous.next = current.next
            else:
                self.head = current.next

    def traverse(self):
        elements = []
        current = self.head

        while current:
            elements.append(str(current.data))
            current = current.next

        print(" -> ".join(elements) if elements else "Empty List")


class DoublyLinkedList:
    def __init__(self):
        self.head = None

    def insert_at_end(self, value):
        if not self.head:
            self.head = DNode(value)
            return

        current = self.head
        while current.next:
            current = current.next

        current.next = DNode(value, None, current)

    def insert_after_node(self, target_value, value):
        current = self.head

        while current and current.data != target_value:
            current = current.next

        if current:
            new_node = DNode(value, current.next, current)

            if current.next:
                current.next.prev = new_node

            current.next = new_node

    def delete_at_position(self, position):
        if not self.head:
            return

        current = self.head

        if position == 0:
            self.head = current.next
            if self.head:
                self.head.prev = None
            return

        for _ in range(position):
            if not current:
                return
            current = current.next

        if current:
            if current.next:
                current.next.prev = current.prev
            if current.prev:
                current.prev.next = current.next

    def traverse(self):
        elements = []
        current = self.head

        while current:
            elements.append(str(current.data))
            current = current.next

        print(" <-> ".join(elements) if elements else "Empty List")


# ------------------ TASK 3: STACK & QUEUE ------------------
class Stack:
    def __init__(self):
        self.container = SinglyLinkedList()

    def push(self, value):
        self.container.insert_at_beginning(value)

    def pop(self):
        if not self.container.head:
            return None

        value = self.container.head.data
        self.container.head = self.container.head.next
        return value

    def peek(self):
        return self.container.head.data if self.container.head else None


class Queue:
    def __init__(self):
        self.front_node = None
        self.rear_node = None

    def enqueue(self, value):
        new_node = Node(value)

        if not self.rear_node:
            self.front_node = self.rear_node = new_node
        else:
            self.rear_node.next = new_node
            self.rear_node = new_node

    def dequeue(self):
        if not self.front_node:
            return None

        value = self.front_node.data
        self.front_node = self.front_node.next

        if not self.front_node:
            self.rear_node = None

        return value

    def front(self):
        return self.front_node.data if self.front_node else None


# ------------------ TASK 4: BALANCED PARENTHESES ------------------
def is_balanced(expression):
    stack = Stack()
    matching_pairs = {')': '(', '}': '{', ']': '['}

    for char in expression:
        if char in matching_pairs.values():
            stack.push(char)

        elif char in matching_pairs:
            if stack.pop() != matching_pairs[char]:
                return False

    return stack.peek() is None


# ------------------ MAIN DRIVER ------------------
if __name__ == "__main__":
    print("--- TASK 1: DYNAMIC ARRAY ---")
    dynamic_array = DynamicArray(2)

    for num in range(1, 11):
        dynamic_array.append(num)

    print(dynamic_array)
    print("Popped:", [dynamic_array.pop() for _ in range(3)])

    print("\n--- TASK 2A: SINGLY LINKED LIST ---")
    sll = SinglyLinkedList()
    sll.insert_at_beginning(3)
    sll.insert_at_end(3)

    print("After inserts:")
    sll.traverse()

    sll.delete_by_value(3)
    print("After deleting 3:")
    sll.traverse()

    print("\n--- TASK 2B: DOUBLY LINKED LIST ---")
    dll = DoublyLinkedList()

    for value in [10, 20, 30]:
        dll.insert_at_end(value)

    dll.insert_after_node(20, 25)
    print("After insert 25 after 20:")
    dll.traverse()

    dll.delete_at_position(1)
    print("After deleting position 1 (20):")
    dll.traverse()

    dll.delete_at_position(2)
    print("After deleting last position:")
    dll.traverse()

    print("\n--- TASK 3: STACK & QUEUE ---")
    stack = Stack()
    queue = Queue()

    stack.push("A")
    stack.push("B")
    print(f"Stack Pop: {stack.pop()} | Peek: {stack.peek()}")

    queue.enqueue("X")
    queue.enqueue("Y")
    print(f"Queue Dequeue: {queue.dequeue()} | Next: {queue.dequeue()}")

    queue.enqueue("Z")
    print(f"Queue Front: {queue.front()}")

    print("\n--- TASK 4: BALANCED PARENTHESES ---")
    for test_case in ["([])", "([)]", "(((", ""]:
        print(f"'{test_case}' -> {is_balanced(test_case)}")