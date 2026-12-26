class Node:
    def __init__(self, order):
        self.order = order           #order kya thi levanu te mate 
        self.next = None


class OrderQueue:
    def __init__(self):
        self.front = None              #first and last jagya difind kre che 
        self.rear = None

    def add_order(self, order):         #order add krva
        new_node = Node(order)

        if self.rear is None:
            self.front = self.rear = new_node   #condition order ne kya kevi rite mukva eni
        else:
            self.rear.next = new_node
            self.rear = new_node

    def serve_order(self):
        if self.front is None:
            print("No orders!")       #order derve thy gya pachi shu krvanu te 
            return

        print("Cooking:", self.front.order)
        self.front = self.front.next

        if self.front is None:             #prkriya purn thya bad  shu krvanu
            self.rear = None


restaurant = OrderQueue()

restaurant.add_order("Pizza")
restaurant.add_order("Burger")
restaurant.add_order("Sandwich")        #add orders

restaurant.serve_order()              # 1 order serve thy gya pachi shu em 
restaurant.serve_order()
restaurant.serve_order()
restaurant.serve_order()