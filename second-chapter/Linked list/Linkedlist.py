# Creating a Node
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


# Creating Nodes
a = Node(10)
b = Node(20)
c = Node(30)

# Connecting Nodes
a.next = b
b.next = c

# Accessing data
print(a.data)
print(a.next.data)
print(a.next.next.data)