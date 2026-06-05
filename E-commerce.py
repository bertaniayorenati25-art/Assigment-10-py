def format_addres(street,city,province,postal_code):
    return f"{street}, city: {city},{province} ({postal_code})"
street = input ("Enter street: ")
city = input("Enter city: ")
province = input ("Enter province: ")
postal_code = input ("Enter postal code: ")

addres = format_addres(street, city, province, postal_code)

print("\nFormatted Addres:")
print(addres)