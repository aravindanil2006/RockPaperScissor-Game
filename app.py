import random

global game,score
score,game = 0,0

while game!=2:
    print("\nYour Score: ",score)
    game = int(input("\n1. Play\n2. Exit\nEnter you choice: "))
    if game == 1:
        print("---------------")
        rand_opt = random.randint(1,3)
        user_opt = int(input(" \n 1. Rock🪨\n 2. Paper📰\n 3.Scissor✂️\n Select an option : "))
        if rand_opt == user_opt:
            print("\nDraw Match")
        if user_opt == 1 and rand_opt == 2:
            print("\nRock🪨(you) V Paper📰(ai) : You Lose ")
            if score > 0:
                score -=1
        if user_opt == 1 and rand_opt == 3:
            print("\nRock🪨(you) V Scissor✂️(ai) : You Won ,Score + 1")
            score +=1
        if user_opt == 2 and rand_opt == 1:
            print("\nPaper📰(you) V Rock🪨(ai) : You Won ,Score + 1") 
            score +=1
        if user_opt == 2 and rand_opt == 3:
            print("\nPaper📰(you) V Scissor✂️(ai) : You Lose ") 
            if score > 0:
                score -=1
        if user_opt == 3 and rand_opt == 1:
            print("\nScissor✂️(you) V Rock🪨(ai) : You Lose ")
            if score > 0:
                score -=1
        if user_opt == 3 and rand_opt == 2:
            print("\nScissor✂️(you) V Paper📰(ai) : You Won ,Score + 1")
            score +=1
   
    if game == 2:
        print("\nThank You!") 
