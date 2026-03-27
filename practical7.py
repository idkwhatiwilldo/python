print("Expert System: Name Reverser")
while True:
    name = input("\nEnter your name: ")
    reversed_name = name[::-1]
    print("Reversed Name is:",reversed_name)
    choice = input("Do you want to continue(yes/no):")

    if choice.lower() == "no":
        print("Exiting the system...")
        break