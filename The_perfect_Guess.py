import random

n = random.randint(1,100)
a = -1
guesses = 0

while(a != n):
    guesses += 1
    a = int(input("Enter the number: "))
    if(n == a):
        print(f"You have guessed the right number {n} in {guesses} attempts")
    
    elif(a>n):
        print("Lower number please")
    
    else:
        print("Higher number please")