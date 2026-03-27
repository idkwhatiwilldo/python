import random
print("Expert Password generator")
character = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890!@#$%^&*"
while True:
    length = int(input("Enter Password length:"))
    passwords = ""
    for i in range(length):
        passwords += random.choice(character)

    print("Generated Password: ",passwords)
    choice = input("Do you want to try again?(yes/no):")

    if choice == "no":
        print("Exiting the system .....")
        break
