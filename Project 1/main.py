'''
1 for snake
-1 for water
0 for gun
'''

import random


computer = random.choice([1, -1, 0])
youstr = input("Enter your choice: ")
youDict = {"s":1, "w":-1, "g":0}
you = youDict[youstr]

print(f"You chose: {you}")
print(f"Computer chose: {computer}")

if(computer == you):
    print("It's a tie!")
if(computer == -1 and you == 1):
    print("You win! Snake drinks water.")

elif(computer == 1 and you == -1):
    print("You lose! Snake drinks water.")

elif(computer == 0 and you == 1):
    print("You lose! Gun kills snake.")

elif(computer == 1 and you == 0):
    print("You win! Gun kills snake.")

elif(computer == 0 and you == -1):
    print("You lose! Water damages gun.")

elif(computer == -1 and you == 0):
    print("You win! Water damages gun.")

else:
    print("Somthing went wrong!")
