age = int(input("Please enter your age :"))

if age >=100:
    print("You are too old to vote")
elif age >= 18 :
   print("You are eligible to vote")
elif age <0:
    print("Sorry, you are not born yet")
else: 
    print("You must be 18+ to sign up")
