# project_easy == 3


import random


def get_choices():
    player_choice =input("enter a choice (rock, paper,scissors):")
    option = ["paper", "rock","scissors"]
    computer_choice= random.choice(option)
    choices = {"player":player_choice,"computer":computer_choice}

    return choices

def check_win(player, computer):
    print(f"you choise {player} ,computer choise {computer}")
    if player == computer:
        return "it is the tie!"
    elif (player == "rock" and computer == "scissors") or \
         (player == "paper" and computer == "rock") or \
         (player == "scissors" and computer == "paper"):
        return "You win!"
    else:
        return "You lose!"


choices= get_choices()
result=check_win(choices["player"], choices["computer"])
print(result)
