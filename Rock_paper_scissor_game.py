import random


slash = '-'
print(slash*50)
print()
print("Welcome to Rock🪨 Paper📜 Scissor✂️ Game")
print()
print("Lets see the Rules of Game")
print()
print("Rule 1: You have to choose thier rock or papaer or scissor")
print("Meanwhile Your opponent also choose one of them")
print("Rule 2: Winning Rules---")
print("Rock defeats Scissors.\n"
      "Scissors defeats Paper.\n"
      "Paper defeats Rock.\n"
      "If both players choose the same option, the round ends in a draw.")

print()
while True:
    s = input("Are you ready: YES OR NO💥")
    if s.lower() == "yes" or s in ["y", "Y"]:
        print("Choices : 1 - rock 🪨, 2 - paper📜, 3 - scissor✂️")
        choice = int(input())
        while choice not in [1, 2, 3]:
            print("Invalid choice. Please choose again.(1-3)")
            choice = int(input())
    else:
        print("You quit the Game 😭")
        print("\nThanks for playing!")
        quit()
    print()
    print("Your choice is: ",choice)
    print()
    print("Now its opponent turn to choose..")
    computerinput = random.randint(1, 3)
    print()
    print("Opponent choice is: ",computerinput)

    match choice:
        case 1:
            if computerinput == 3:
                print("You Won")
            elif computerinput == 1:
                print("Its a draw")
            else:
                print("Opponent Wins you lose")
        case 2:
            if computerinput == 1:
                print("You Won")
            elif computerinput == 2:
                print("Its a draw")
            else:
                print("Opponent Wins you lose")
        case 3:
            if computerinput == 2:
                print("You Won")
            elif computerinput == 3:
                print("Its a draw")
            else:
                print("Opponent Wins you lose")
    
   
    
