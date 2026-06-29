 
rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''
give=int(input("choose 1 for rock ,choose 2 for paper ,choose 3 for scissors "))
if give==1:
    print(rock)
elif give==2:
    print(paper)
else:
    print(scissors)
import random
num=random.randint(1,3)
if num==1:
    print(rock)
elif num==2:
    print(paper)
else:
    print(scissors)
if (num==1 and give==2) or (num==2 and give==3) or (num==3 and give==1):
    print("you win")
elif(num==1 and give==3) or (num==2 and give==1) or (num==3 and give==2):
    print("you loose")
else:
    print("try again")

