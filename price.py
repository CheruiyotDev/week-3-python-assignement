# Function to calculate discount
def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        discounted_price = price * (100 - discount_percent) / 100
        return discounted_price
    else:
        return price

# Ask user to enter the original price and discount percent
price = int(input("Enter the originla price: "))
discount = int(input("Enter the discunt percent provided: "))


# Print the final price
final_price = calculate_discount(price, discount)
print(f"The final price is {final_price}.")
