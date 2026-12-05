"""
main
"""

from models.product import Product

def main() -> None:
    product = Product(1, "Corsair: K65 (Keyboard)", 750, 10, 1)

    print(product)

    product.add_stock(5)
    product.remove_stock(3)
    product.update_price(800)

    print(product.get_inventory_value())

    print(product)

if __name__ == "__main__":
    main()
