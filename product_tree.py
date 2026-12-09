class ProductNode:
    def __init__(self, product_id: int, name: str, price: float, stock: int = 0):
        self.product_id = product_id
        self.name = name
        self.price = price
        self.stock = stock
        self.left = None
        self.right = None

    def to_dict(self) -> dict:
        return {
            "product_id": self.product_id,
            "name": self.name,
            "price": self.price,
            "stock": self.stock,
        }


class ProductBST:
    def __init__(self):
        self.root = None

    def insert(self, product_id: int, name: str, price: float, stock: int = 0) -> tuple[bool, str]:
        if self.root is None:
            self.root = ProductNode(product_id, name, price, stock)
            return True, "Product added"

        return self._insert_recursive(self.root, product_id, name, price, stock)

    def _insert_recursive(self, current: ProductNode, product_id: int, name: str, price: float, stock: int):
        if product_id == current.product_id:
            return False, "Product ID already exists"

        if product_id < current.product_id:
            if current.left is None:
                current.left = ProductNode(product_id, name, price, stock)
                return True, "Product added"
            return self._insert_recursive(current.left, product_id, name, price, stock)
        else:
            if current.right is None:
                current.right = ProductNode(product_id, name, price, stock)
                return True, "Product added"
            return self._insert_recursive(current.right, product_id, name, price, stock)

    def search(self, product_id: int) -> dict | None:
        node = self._search_recursive(self.root, product_id)
        return node.to_dict() if node else None

    def _search_recursive(self, current: ProductNode | None, product_id: int) -> ProductNode | None:
        if current is None:
            return None
        if product_id == current.product_id:
            return current
        if product_id < current.product_id:
            return self._search_recursive(current.left, product_id)
        return self._search_recursive(current.right, product_id)