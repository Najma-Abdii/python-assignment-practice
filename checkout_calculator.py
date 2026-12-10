# Part 1: store information stored in variables
store_name = "LAYALINA SHOP"   # string: text in quotes
tax_rate = 0.08                 # float: decimal number
free_bag_limit = 3              # integer: whole number
is_store_open = True            # boolean: True/False, capital T, no quotes 

# Part 2: get shopper info and convert types
first_name = input("Enter your first name: ")              # stays a string
item_price = float(input("Enter item price: "))    # string -> float
quantity = int(input("Enter the quantity purchased:"))    # string -> integer
member_status = input("Loyalty member? (yes/no): ")  # stays a string 
    

print (first_name)
print(item_price)
print(quantity)
print(member_status)

# Part 3: calculating the transaction totals
subtotal = 300
tax_amount = 24
total_cost = 324

print(subtotal, tax_amount, total_cost)

# Part 3 (assumed): arithmetic
subtotal = item_price * quantity
tax_amount = subtotal * tax_rate
total_cost = subtotal + tax_amount

# Part 4: comparison and logical operators decide the perks
gets_free_bag = quantity >= free_bag_limit
is_member = member_status.lower() == "yes"
gets_discount = is_member and subtotal >= 20.0

# Part 5: applying the discount and printing the receipt
final_total = total_cost - (5.0 * gets_discount)

receipt = f"""----- RECEIPT -----
{store_name}
Customer: {first_name}
Final total: ${final_total:.2f}
Free bag: {gets_free_bag}
Member discount: {gets_discount}"""
print(receipt)

cash_tendered=(432.0)
is_payment_enough=cash_tendered >=round(final_total, 2)
change_due =round(cash_tendered-final_total, 2)
print("Payment enough:", is_payment_enough)
print(f"Change due: ${change_due:.2f}") 
