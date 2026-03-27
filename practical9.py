print("Expert text formatter")
while True:
    
    text = input("\nEnter text: ")
    print("\n1. Uppercase")
    print("\n2. Lowercase")
    print("\n3. Titlecase")
    print("\n4. Exit")
    
    choice = int(input("Enter your choice: "))
    if choice == 1:
        print("Formatted text: ",text.upper())
    elif choice == 2:
        print("Formatted text: ",text.lower())
    elif choice == 3:
        print("Formatted text: ",text.title())
    elif choice == 4:
        print("Exiting the system...")
        break
    else:
        print("Invalid choice")
