import random

options  = ["rock ,paper, scissors"]

user_choice = input("choose rock , paper, scissors")

computer_choice = random.choice(options)

print("you chosed",user_choice)
print("computer choosed",computer_choice)

if user_choice == computer_choice:
    print("it a tie")
elif user_choice=="rock"and computer_choice == "scissors":
    print("rock smashes scissors , u win")
elif user_choice=="paper" and computer_choice == "rock":
    print (" paper cover rock ,  u win")

elif user_choice == "scissors" and computer_choice == "paper":
    print("scissors cuts paper, u win")

else: 
    print("u lose")