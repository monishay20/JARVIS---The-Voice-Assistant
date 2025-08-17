import random
'''
1 for rock
-1 for paper
0 for scissors
'''
computer = random.choice([-1,0,1])
youstr = input("Enter your choice: ") # write r,p or s in input
yourDict = {"r":1, "p":-1, "s":0}
reverseDict = {1:"Rock", -1:"Paper", 0:"Scissor"}

you = yourDict[youstr]

print(f"you choose: {reverseDict[you]}\ncomputer choose: {reverseDict[computer]}")

if(you==computer):
    print("It's draw")

else:
    if(computer == 1 and you == -1):
        print("you win!")

    elif(computer == 1 and you == 0):
        print("you lose!")

    elif(computer == -1 and you == 1):
        print("you lose!")

    elif(computer == -1 and you == 0):
        print("you win!")

    elif(computer == 0 and you == -1):
        print("you lose!")

    elif(computer == 0 and you == 1):
        print("you win!")                    
    else:
        print("something went wrong.....")    