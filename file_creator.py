name = input ("What's your name? \n")
color = input ("What's your favorite color? \n")
color = input ("Your favorite color is {Red}.")
with open('example.txt', 'w') as file:
    file.write(f"{name} created this file")
with open('example.txt', 'w') as file:    
    file.write(f"{color} created this file")