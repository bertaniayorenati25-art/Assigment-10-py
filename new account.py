def create_username(full_name, birth_year):
    first_name = full_name.split()[0].lower()
    last_two_digits = str(birth_year)[-2:]
    return first_name + last_two_digits

full_name = input("Enter full name: ")
birth_year = input("Enter birth year: ")

username = create_username(full_name, birth_year)

print(f"\nGenerated username: {username}")