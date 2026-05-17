class Node:
    def __init__(self, value, next_node):
        self.value = value
        self.next_node = next_node


class LinkedList:
    def __init__(self):
        self.size = 0
        self.head = None

    def __len__(self):
        return self.size

    # Поиск
    def find(self, index):
        if index is None or index < 0 or index >= self.size:
            return None

        current_node = self.head
        current_index = 0

        while current_index != self.size and current_node is not None:
            if current_index == index:
                return current_node.value
            current_node = current_node.next_node
            current_index += 1

        return None

    def find_node(self, index):
        if index is None or index < 0 or index >= self.size:
            return None

        current_node = self.head
        current_index = 0

        while current_index != self.size and current_node is not None:
            if current_index == index:
                return current_node
            current_node = current_node.next_node
            current_index += 1

        return None

    def index(self, value):
        current_node = self.head
        current_index = 0

        while current_index != self.size and current_node is not None:
            if current_node.value == value:
                return current_index
            current_node = current_node.next_node
            current_index += 1

        return None

    ## Функции вставки
    def push_f(self, value):
        if self.head is None:
            node = Node(value, None)
            self.head = node
            self.size += 1
        else:
            node = Node(value, self.head)
            self.head = node
            self.size += 1

    def push_l(self, value):
        node = Node(value, None)
        if self.head is None:
            self.head = node
            self.size += 1
        else:
            current_node = self.head
            current_index = 0
            while current_index != self.size-1:
                current_node = current_node.next_node
                current_index += 1
            current_node.next_node = node
            self.size += 1
        return None

    def push_for_index(self, value, index):
        if index is None or index < 0 or (index > self.size and index != 0):
            return None
        node = Node(value, self.find_node(index))

        if index == 0:
            self.head = node
            self.size += 1
            return None
        node_prev = self.find_node(index-1)
        node_prev.next_node = node
        self.size += 1
        return None

    def change_for_index(self, value, index):
        if index is None or index < 0 or index >= self.size:
            return None
        node = Node(value, self.find_node(index+1))

        if index == 0:
            self.head = node
            self.size += 1
            return None
        node_prev = self.find_node(index-1)
        node_prev.next_node = node
        self.size += 1
        return None

    # Удаление элеменов
    def delete(self, index):
        if index is None or index < 0 or index >= self.size:
            return None

        if index == 0:
            if self.head is None:
                return None
            self.head = self.head.next_node
            self.size -= 1
            return None

        node_prev = self.find_node(index - 1)
        if node_prev is None or node_prev.next_node is None:
            return None

        node_del = node_prev.next_node
        node_prev.next_node = node_del.next_node
        self.size -= 1
        return None



    def delete_all(self):
        self.size = 0
        self.head = None
    # Показ
    def show(self):
        current_node = self.head
        current_index = 0
        while current_index != self.size and current_node is not None:
            print(current_node.value)
            try:
                print(f'next: {current_node.next_node.value}')
            except AttributeError:
                pass
            current_node = current_node.next_node
            current_index += 1

#Проверка новых функций
lst = LinkedList()
lst.push_f(2)
lst.push_f(3)
lst.push_l(4)
lst.push_f(5)
# lst.push_for_index(6,4)
lst.show()
# print('------')
# lst.change_for_index(7,0)
# lst.show()
# print('---------')
# print(lst.index(3))