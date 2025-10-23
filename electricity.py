
units = int(input("Enter number of units consumed: "))

rate_per_unit = 5

total_bill = units * rate_per_unit

if total_bill > 1000:
    discount = total_bill * 0.10  # 10% discount
else:
    discount = 0

final_bill = total_bill - discount

print(f"Units Consumed: {units}")
print(f"Total Bill: ₹{total_bill}")
print(f"Discount Applied: ₹{discount}")
print(f"Final Bill: ₹{final_bill}")