import random
def get_computer_choice():
    choice = ["Rock","Paper","Scissor"]
    computer_choice = random.choice(choice)
    print("Computer choice is",computer_choice)
    return computer_choice


def get_player_choice():
    user_choice =input("Enter your choice:")
    return user_choice

def check_winner(computer_choice,user_choice):
    if computer_choice == user_choice:
        print("Draw")
    elif (user_choice=="Paper" and computer_choice == "Scissor") or (user_choice =="Rock" and computer_choice== "Paper") or (user_choice=="Scissor" and computer_choice=="Rock"):
        print("computer Wins")
    else:
        print("User Wins")

def play_game():
    while True:
        computer_choice=get_computer_choice()
        user_choice=get_player_choice()
        check_winner(computer_choice,user_choice)

play_game()

