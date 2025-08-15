
# Function to calculate discount
def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)
        final_price = price - discount_amount
        return final_price
    else:
        return price

# Prompt user for inputs
try:
    original_price = float(input("Enter the original price: "))
    discount = float(input("Enter the discount percentage: "))

    # Calculate final price
    final_price = calculate_discount(original_price, discount)

    # Display result
    if discount >= 20:
        print(f"Final price after {discount}% discount: {final_price}")
    else:
        print(f"No discount applied. Price remains: {final_price}")

except ValueError:
    print("Please enter valid numeric values.")
