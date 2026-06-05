def check_discount(total_price, ticket_quantity, coupon_code):
    if coupon_code == "NONTONSERU" and ticket_quantity >= 2:
        total_price -= 15000
    return total_price

total_price = int(input("Enter total price: "))
ticket_quantity = int(input("Enter ticket quantity: "))
coupon_code = input("Enter coupon code: ")

final_price = check_discount(total_price, ticket_quantity, coupon_code)

print(f"\nFinal price: Rp{final_price}")