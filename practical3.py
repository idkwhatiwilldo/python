import random

print("Ai Expert:Probability-Based Prediction")

weather = ["Sunny 50%","Rainy 30%","Cloudy 20%"]
probabilities = [0.5,0.3,0.2]

while True:
    predict = input("Do you want to predict weather(yes/no):").lower()
    if predict != "yes":
        print("Exiting system.....")
        break
    result = random.choices(weather,weights=probabilities,k=1)
    print("Predicted weather is: ",result[0])
