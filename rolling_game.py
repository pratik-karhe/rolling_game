#import module
import random

#loop
while True:
# ask for roll
    choice = input("roll the dice (y/n) : ").lower()

# if user enter y 
    if choice == "y":

# generate two random number
        die1= random.randint(1,6)
        die2 = random.randint(1,6)
        

# print them
        print(f"{die1} & { die2}")

# print thank you massage 
    elif choice == "n":
        print("thank you for playing.....")
        break

# else : print invalid choice
    else:
        print("invalid choice...")

