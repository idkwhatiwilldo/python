print("Expert System: Words Counter ")
while True:
    text = input("\nEnter a sentence: ")
    words = text.split()
    count =len(words)
    print("Number of words: ",count)
    choice = input("Do you want to enter another sentence(yes/no): ")
    if choice.lower() == "no":
        print("Exiting system...")
        break
