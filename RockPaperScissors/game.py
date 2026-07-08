import random

item_list = ["Rock", "Paper", "Scissor"]

def play_game(user_choice):
    comp_choice = random.choice(item_list)

    if user_choice == comp_choice:
        result = "It's a Tie!"

    elif user_choice == "Rock":
        if comp_choice == "Paper":
            result = "Computer Wins!"
        else:
            result = "You Win!"

    elif user_choice == "Paper":
        if comp_choice == "Scissor":
            result = "Computer Wins!"
        else:
            result = "You Win!"

    elif user_choice == "Scissor":
        if comp_choice == "Rock":
            result = "Computer Wins!"
        else:
            result = "You Win!"

    else:
        result = "Invalid Choice"

    return comp_choice, result