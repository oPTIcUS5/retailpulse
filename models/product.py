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

        if stock < 0 or isinstance(stock, float):
            raise ValueError("[ERROR]: Stock must be >= 0")
        if name == "" or name == " ":
            raise ValueError("[ERROR]: Name must be not VOID")
        if product_id <= 0:
            raise ValueError("[ERROR]: ProductID must be > 0")
        if category_id <= 0:
            raise ValueError("[ERROR]: CategoryID must be > 0")


        self.__product_id = product_id
        self.__name = name
        self.updatePrice(price)
        self.__stock = stock
        self.__category_id = category_id

    # getters
    @property
    def product_id(self):
        return self.__product_id

    @property
    def name(self):
        return self.__name

    @property
    def stock(self):
        return self.__stock

    @property
    def price(self):
        return self.__price

    @property
    def category_id(self):
        return self.__category_id

    # public methods
    def addStock(self, stock: int) -> None:
        if isinstance(stock, float):
            raise ValueError("[ERROR]: Must be type -> int")
        elif stock <= 0:
            raise ValueError("[ERROR]: Stock quantity must be > 0")
        else:
            self.__stock += stock


    def removeStock(self, quantity: int) -> None:
        if self.__validateNumber(quantity) == False:
            raise ValueError("[ERROR]: Quantity must be > 0")
        elif quantity > self.stock:
            raise ValueError("[ERROR]: quantity must be < actual_stock")
        else:
            self.__stock -= quantity


    def updatePrice(self, price: float) -> None:
        if self.__validateNumber(price) == False:
            raise ValueError("[ERROR]: Price must be > 0")
        else:
            self.__price = float(price)


    def getInventoryValue(self) -> float:
        return self.__stock * self.__price


    def __validateNumber(self, number: float) -> bool:
        """
        generic method to validate:
        price, stock
        """
        if number > 0:
            return True
        else:
            return False

    def __str__(self) -> str:
        return f"{self.product_id} | {self.name} | {self.price} | {self.stock} | {self.category_id}"
