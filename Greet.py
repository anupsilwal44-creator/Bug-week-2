
def name():
    full_name = input("Enter your first and last name: ")

    a = full_name.find(" ")

    first_name = full_name[:a]
    last_name = full_name[a + 1:]

    print(f"Hi {first_name.capitalize()} {last_name.capitalize()}")


name()