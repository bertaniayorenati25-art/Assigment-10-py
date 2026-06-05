def calculate_split_bill(total_bill, number_of_people, tip_percentage):
    total_with_tip = total_bill + (total_bill * tip_percentage / 100)
    return total_with_tip / number_of_people

total_bill = int(input("Enter total bill: "))
number_of_people = int(input("Enter number of people: "))
tip_percentage = int(input("Enter tip percentage: "))

amount_per_person = calculate_split_bill(
    total_bill,
    number_of_people,
    tip_percentage
)

print(f"\nEach person should pay: Rp{amount_per_person}")
