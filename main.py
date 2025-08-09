choix = input ("what do you choose? type 0 for rock, 1 for paper or 2 for scissors. ")
new_choix = int(choix)
print ("\n")
if new_choix == 0:
  print("""rock\n
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
""")
elif new_choix == 1:
  print("""Paper\n    
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
""")
elif new_choix == 2:
  print("""scissors\n
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
""")
  print ("\n")
print("Computer chose:")
import random
computer_choose = random.randint(0,2)
if computer_choose == 0:
  print("""rock\n
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
""")
elif computer_choose == 1:
  print("""Paper\n    
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
""")
elif computer_choose == 2:
  print("""scissors\n
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
""")

#interpreter 
if new_choix == computer_choose:
  print ("it's a draw")
elif new_choix == 0 and computer_choose ==2:
  print ("You win!")
elif new_choix == 2 and computer_choose ==0:
  print ("You lose!")
elif new_choix == 1 and computer_choose ==0:
  print ("You win!")
elif new_choix == 0 and computer_choose ==1:
  print ("You lose!")
elif new_choix == 2 and computer_choose ==1:
  print ("You win!")
elif new_choix == 1 and computer_choose ==2:
  print ("You lose!")