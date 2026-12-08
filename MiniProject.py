#Guessing game
import random
def play_game():
    lucky_num= random.randint(1,50)

    while True:
        user_num= int(input("Guess the number :"))
        if user_num==lucky_num:
            print("You guessed the correct number")
            print("Lucky number is :", lucky_num)
            break
        elif user_num > lucky_num:
            print("too high,try again")
        else:
            print("too low,try again")
    print("Thank you for playing")
play_game()
