def calculate_loyalty_points(total_transaction, member_status):
    if member_status == False:
        return 0

    return total_transaction // 20000

total_transaction = int(input("Enter total transaction: "))
member_input = input("Member status (True/False): ")

member_status = member_input.lower() == "true"

points = calculate_loyalty_points(total_transaction, member_status)

print(f"\nLoyalty points earned: {points}")