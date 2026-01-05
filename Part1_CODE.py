FDCHARG = float(input("What is the total charge for the food: $"))

tipz = FDCHARG * 0.18
sales_tax = FDCHARG * 0.07

total = FDCHARG + tipz + sales_tax

# OUTPUT RESULTS
print(f"Food Charge: ${FDCHARG:.2f}")
print(f"Tip (18%): ${tipz:.2f}")
print(f"Sales Tax (7%): ${sales_tax:.2f}")
print(f"Total Amount: ${total:.2f}")