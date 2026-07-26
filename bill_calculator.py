customer_name = input("What is your name? ")
item = input("Name of the item: ")
price = float(input("Enter the price of one item: "))
quantity = int(input("Enter the quantity: "))

subtotal = price * quantity
tax_percentage = float(input("Enter the tax percentage: "))
tax_amount = subtotal * (tax_percentage / 100)
total = subtotal + tax_amount

print("\n----- BILL SUMMARY -----")
print(f"Customer Name: {customer_name}")
print(f"Item: {item}")
print(f"{quantity} {item}(s) at ${price:.2f} each = ${subtotal:.2f}")
print(f"Tax ({tax_percentage:.0f}%): ${tax_amount:.2f}")
print(f"Grand Total: ${total:.2f}")