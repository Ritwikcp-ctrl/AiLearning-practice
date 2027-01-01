# Lets understand the if and else statement : 

age = int(input("Enter the age : "))

if age >= 18:
    print("You are now signed up!")
elif age < 0:
    print("You are not born yet!")
elif age > 10:
    print("You are almost there...")
else:
    print("You are not authorized , get out!")


weight = float(input("Enter your weight : "))
unit = input("Kilogram or punds ? (K or L) :")

if unit == "k":
    weight = weight * 2.205
    unit = "Lbs."
elif unit == "L":
    weight = weight / 2.205
    unit = "kgs."
else :
    print("Unit is not valid")

print (f" weight is : {round(weight,1)} {unit}")
