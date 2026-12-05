"""
Product Class
"""

class Product:
    """
    product_id -> int
    name -> str
    price -> float
    stock -> int
    category_id -> int
    """

    def __init__(self, product_id: int, name: str, price: float, stock: int, category_id: int):
        self.product_id = product_id
        self.name = name
        self.price = price
        self._stock = stock
        self.category_id = category_id

    def add_stock(self, stock: int) -> None:
        if stock <= 0:
            raise ValueError("[ERROR]: Stock quantity must be > 0")
        else:
            self.stock += stock


    def remove_stock(self, quantity: int) -> None:
        if quantity <= 0:
            raise ValueError("[ERROR]: Quantity must be > 0")
        elif quantity > self.stock:
            raise ValueError("[ERROR]: quantity must be < actual_stock")
        else:
            self.stock -= quantity


    def update_price(self, price: float) -> None:
        if price <= 0:
            raise ValueError("[ERROR]: Price must be > 0")
        else:
            self.price = float(price)


    def get_inventory_value(self) -> float:
        return self.stock * self.price


    def __str__(self) -> str:
        return f"{self.product_id} | {self.name} | {self.price} | {self.stock} | {self.category_id}"
