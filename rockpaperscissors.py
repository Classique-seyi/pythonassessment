import random

rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

choices = [rock, paper, scissors]

user_input = int(input("What do you choose? Type 0 for Rock, 1 for Paper, or 2 for Scissors: "))



if user_input >= 3 or user_input < 0:
    print("What's wrong with you")
else:
    print(choices[user_input])
    computer = random.randint(0, 2)
    print("Computer chose:")
    print(choices[computer])

    if (user_input == 0 and computer == 2) or (user_input == 1 and computer == 0) or (user_input == 2 and computer == 1):
        print("You win!")

    elif (user_input == 0 and computer == 1) or (user_input == 2 and computer == 0) or (user_input == 1 and computer == 2):
        print("You lose!")

    elif user_input == computer:
        print("It's a draw")
