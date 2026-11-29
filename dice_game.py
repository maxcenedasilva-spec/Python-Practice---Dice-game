# Dice game project 
import random

dice_1  = random.randint(1, 6)
dice_2  = random.randint(1, 6)


user = input("Roll the dice ? (y/n): ")
if user == ("y"):
        print([dice_1 , dice_2]) 
elif user == ("n"):
         print("Thanks for playing !")
else:
         print("Invalid choice! ")
