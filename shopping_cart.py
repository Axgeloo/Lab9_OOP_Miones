
# Additional Exercise 3: Online Shopping Cart System

class Product:

    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock


class ShoppingCart:

    def __init__(self):
        self.cart = {}

    def add_product(self, product, quantity):

        if quantity <= 0:
            print("Invalid quantity.")
            return

        if quantity > product.stock:
            print("Not enough stock available.")
            return

        product.stock -= quantity

        if product.name in self.cart:
            self.cart[product.name][1] += quantity
        else:
            self.cart[product.name] = [product, quantity]

        print(f"{product.name} added to cart.")

    def remove_product(self, name):

        if name in self.cart:

            product, quantity = self.cart[name]

            product.stock += quantity

            del self.cart[name]

            print(f"{name} removed from cart.")

        else:
            print("Product not found in cart.")

    def display_cart(self):

        print("\n===== SHOPPING CART =====")

        total = 0

        if not self.cart:
            print("Your cart is empty.")
            return

        for name, item in self.cart.items():

            product, quantity = item

            subtotal = product.price * quantity

            total += subtotal

            print(
                f"{name} x {quantity} = P{subtotal:.2f}"
            )

        print(f"Total Price: P{total:.2f}")


# Available products
products = {
    "1": Product("Laptop", 30000, 5),
    "2": Product("Mouse", 500, 10),
    "3": Product("Keyboard", 1200, 8)
}

cart = ShoppingCart()


while True:

    print("\n===== ONLINE SHOPPING =====")
    print("1. View Products")
    print("2. Add Product")
    print("3. Remove Product")
    print("4. View Cart")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":

        print("\nAVAILABLE PRODUCTS")

        for key, product in products.items():

            print(
                f"{key}. {product.name} - "
                f"P{product.price} | Stock: {product.stock}"
            )

    elif choice == "2":

        product_id = input("Enter product number: ")

        if product_id in products:

            quantity = int(input("Enter quantity: "))

            cart.add_product(
                products[product_id],
                quantity
            )

        else:
            print("Invalid product selection.")

    elif choice == "3":

        name = input("Enter product name to remove: ")

        cart.remove_product(name)

    elif choice == "4":

        cart.display_cart()

    elif choice == "5":

        print("Thank you for shopping!")

        break

    else:

        print("Invalid choice.")
