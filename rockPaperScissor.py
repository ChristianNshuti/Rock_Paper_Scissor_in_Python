import random 

print("Welcome to rock,paper,scissor game")
print('*' * 35)
print("To exit type 'exit'")
looping = True
while looping == True:
    user_move = input("Choose between rock,paper and scissor(r,p,s): ")
    computer_move = random.random()
    if user_move.lower() == 'r':
        if computer_move <= 0.333:
            print("You: Rock")
            print("Computer: Rock")
            print("Its a tie!")

        elif computer_move >= 0.333 and computer_move <= 0.666:
            print("You: Rock")
            print("Computer: Paper")
            print("You loose!")

        elif computer_move > 0.666:
            print("You: Rock")
            print("Computer: Scissor")
            print("You win!")

    elif user_move.lower() == 'p':
        if computer_move <= 0.333:
            print("You: Paper")
            print("Computer: Rock")
            print("You win!")

        elif computer_move >= 0.333 and computer_move <= 0.666:
            print("You: Paper")
            print("Computer: Paper")
            print("Its a tie!")

        elif computer_move > 0.666:
            print("You: Paper")
            print("Computer: Scisssor")
            print("You loose!")

    elif user_move.lower() == 's':
        if computer_move <= 0.333:
            print("You: Scissor")
            print("Computer: Rock")
            print("You loose!")

        elif computer_move >= 0.333 and computer_move <= 0.666:
            print("You: Scissor")
            print("Computer: Paper")
            print("You win!")

        elif computer_move > 0.666:
            print("You: Scissor")
            print("Computer: Scisssor")
            print("Its a tie!")

    elif user_move.lower() == 'exit':
        print("Good Bye!")
        print('*' * 10 )
        break

    else:
        print("Invalid input!")

        

