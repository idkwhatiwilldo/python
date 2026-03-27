numbers = []
n = int(input("Enter the size of element: "))
print("Enter the elements in sorte way: ")
for i in range(n):
    num = int(input())
    numbers.append(num)
while True:
    print("\n1. Search for an element:")
    print("\n2. Exit")
    print("\nEnter your choice: ")
    choice = int(input())
    
    if choice == 1:
        key = int(input("Enter element to search: "))
        low = 0
        high = len(numbers)-1
        found = False
        while True:
            mid = (low+high)//2
            if numbers[mid] == key:
                print("Element found at position: ",mid+1)
                found = True
                break
            elif numbers[mid]<key:
                low = mid+1
            else:
                high = mid -1
            
        if not found:
            print("Element was not found")
    elif choice ==2:
        print("Exiting the program...")
        break
    else:
        print("Invalid choice")