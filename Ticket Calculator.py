print("Welcome to the ticket counter")
age=int(input("What is your age? "))
height=int(input("What is your height? "))
if height >= 120:
  if age <=12:
    print("you receive a free ticket")
  elif age <=18:
    print("You receive a 50 percent off on ticket")
  else:
    print("You need to pay the full amount")
else:
  print("Your height doesn't match")