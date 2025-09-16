import random

def gameWin(Comp , You):
    if Comp == You:
        return None
    elif Comp == 'r':
        if You == 's':
           return False
        elif You =='p':
           return True
    elif Comp == 's':
        if You == 'r':
           return False
        elif You =='p':
           return True
    elif Comp == 'p':
        if You == 's':
           return False
        elif You =='r':
           return True
        
print("Comp Turn: Rock(r) Paper(p) or Scissor(s)?")
randNO = random.randint(1, 3)
if randNO == 1:
   Comp ='r'
elif randNO == 2:
   Comp ='s'
elif randNO ==3:
   Comp ='p'


You=input("Your Turn: Rock(r) Paper(p) or Scissor(s)?")
a = gameWin(Comp,You)

print(f"Comp Choose:{Comp}")
print(f"You Choose:{You}")

if a == None:
   print("The game is Tie!")
elif a:
   print("You win the game! ")
else:
   print("You loose the game!")