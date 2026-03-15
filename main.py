id = input("ID: ")
first_name = input("First name: ")
last_name = input("Last name: ")
email = input("Email: ")
phone = input("Phone number: ")

with open("store.txt", "a") as file:
    file.write(f"{id},{first_name},{last_name},{email},{phone}\n")


with open("store.txt", "r") as file:
    lines = file.readlines()

print("\nUsers:")
for line in lines:
    id, first_name, last_name, email, phone = line.strip().split(",")
    print(id, first_name, last_name, email, phone)