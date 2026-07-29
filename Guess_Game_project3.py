def generate_number(num):
    return num


def get_guess():
    guess = int(input("Enter a number:"))
    return guess

def check_guess(num,guess):
    if guess > num:
        return "Too High"
    elif guess < num:
        return "Too Low"
    else:
        return "Correct" 
num = generate_number(50)

def play_game(num):
    attempt = 0
    

    while True:
        attempt += 1
        guess = get_guess()
        check = check_guess(num,guess)
        print(check)
        if check == "Correct":
            print(" Your no of Attempts are :",attempt)
            break

play_game(num)

