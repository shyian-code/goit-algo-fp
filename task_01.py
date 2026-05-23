class Node:
    def __init__(self, data=None):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def insert_at_end(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
        else:
            cur = self.head
            while cur.next:
                cur = cur.next
            cur.next = new_node

    def print_list(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")

    # 1. Реверсування списку
    def reverse(self):
        prev = None
        current = self.head
        while current is not None:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        self.head = prev

    # 2. Сортування злиттям (Merge Sort)
    def merge_sort(self, head):
        if head is None or head.next is None:
            return head

        middle = self.get_middle(head)
        next_to_middle = middle.next
        middle.next = None

        left = self.merge_sort(head)
        right = self.merge_sort(next_to_middle)

        sorted_list = self.sorted_merge(left, right)
        return sorted_list

    def get_middle(self, head):
        if head is None:
            return head
        slow = head
        fast = head
        while fast.next is not None and fast.next.next is not None:
            slow = slow.next
            fast = fast.next.next
        return slow

    def sorted_merge(self, a, b):
        result = None
        if a is None:
            return b
        if b is None:
            return a

        if a.data <= b.data:
            result = a
            result.next = self.sorted_merge(a.next, b)
        else:
            result = b
            result.next = self.sorted_merge(a, b.next)
        return result

    def sort(self):
        self.head = self.merge_sort(self.head)

# 3. Об'єднання двох відсортованих списків
def merge_two_sorted_lists(list1, list2):
    dummy = Node(0)
    tail = dummy
    
    l1 = list1.head
    l2 = list2.head
    
    while l1 is not None and l2 is not None:
        if l1.data <= l2.data:
            tail.next = l1
            l1 = l1.next
        else:
            tail.next = l2
            l2 = l2.next
        tail = tail.next
        
    if l1 is not None:
        tail.next = l1
    else:
        tail.next = l2
        
    merged_list = LinkedList()
    merged_list.head = dummy.next
    return merged_list

if __name__ == "__main__":
    llist1 = LinkedList()
    for el in [3, 1, 5]: llist1.insert_at_end(el)
    
    llist1.reverse()
    llist1.sort()

    llist2 = LinkedList()
    for el in [2, 4, 6]: llist2.insert_at_end(el)
    llist2.sort()
    
    merged = merge_two_sorted_lists(llist1, llist2)
    print("Об'єднаний відсортований список:")
    merged.print_list()