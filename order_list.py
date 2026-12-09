class OrderNode:
    def __init__(self, order_id: int, customer: str, items: list[dict], total: float, status: str = "created"):
        self.order_id = order_id
        self.customer = customer
        self.items = items 
        self.total = total
        self.status = status
        self.next = None

    def to_dict(self) -> dict:
        return {
            "order_id": self.order_id,
            "customer": self.customer,
            "items": self.items,
            "total": self.total,
            "status": self.status,
        }


class OrderLinkedList:
    def __init__(self):
        self.head = None

    def append(self, order_id: int, customer: str, items: list[dict], total: float, status: str = "created") -> tuple[bool, str]:
        if self.find_node(order_id) is not None:
            return False, "Order ID already exists"

        new_node = OrderNode(order_id, customer, items, total, status)
        if self.head is None:
            self.head = new_node
            return True, "Order created"

        current = self.head
        while current.next is not None:
            current = current.next
        current.next = new_node
        return True, "Order created"

    def find_node(self, order_id: int) -> OrderNode | None:
        current = self.head
        while current is not None:
            if current.order_id == order_id:
                return current
            current = current.next
        return None

    def get_by_id(self, order_id: int) -> dict | None:
        node = self.find_node(order_id)
        return node.to_dict() if node else None

    def get_all(self) -> list[dict]:
        orders = []
        current = self.head
        while current is not None:
            orders.append(current.to_dict())
            current = current.next
        return orders

    def update(self, order_id: int, customer: str | None = None, items: list[dict] | None = None, total: float | None = None, status: str | None = None) -> dict | None:
        node = self.find_node(order_id)
        if node is None:
            return None

        if customer is not None:
            node.customer = customer
        if items is not None:
            node.items = items
        if total is not None:
            node.total = total
        if status is not None:
            node.status = status

        return node.to_dict()

    def delete(self, order_id: int) -> bool:

        deleted_count = 0

        if self.head is None:
            return False

        if self.head.order_id == order_id:
            self.head = self.head.next
            return True

        prev = self.head
        current = self.head.next
        while current is not None:
            if current.order_id == order_id:
                prev.next = current.next
                return True
            prev = current
            current = current.next

        return False