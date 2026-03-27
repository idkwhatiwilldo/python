print("=====================")
print("Simple Medical Expert")
print("=====================")
while True:
    print("Answer the following question with yes/no: ")
    fever = input("Do you have fever?").lower()
    cough = input("Do you have cough?").lower()
    headache = input("Do you have Headache?").lower()
    print("\nDiagonasis Result: ")
    if fever == "yes" and cough == "yes":
        print("You have Flu")
    elif fever == "yes" and headache =="yes":
        print("you have Viral fever")
    elif cough == "yes" and fever == "no":
        print("Yu have common cold")
    else:
        print("Symptomps are unclear please consult a doctor")

    again = input("Do you want to try again?(yes/no):").lower()

    if again != "yes":
        print("Thank you exiting the system..")
        break