from datetime import datetime
def predict_age(birth_year):
    current_year = datetime.now().year
    age = current_year - birth_year
    return age

birth_year = int(input("Enter your birth year: "))
age = predict_age(birth_year)
print("Predicted age is: ",age)