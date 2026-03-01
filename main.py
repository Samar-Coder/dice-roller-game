import random
import time

print("Welcome to the Digital Dice Roller! ")

while True:
    sides = int(input("Enter the number of sides on you dice (e.g., 6, 8, 10, 20)"))
    rolls = int(input("How many dice would you like to roll?"))

    print("Rolling the dice...")
    time.sleep(1)

    results = [random.randint(1, sides) for _ in range(rolls)]
    print(f"You rolled: {results}")

    again = input("Would you like to roll again? (yes/no)").strip().lower()
    if again != "yes":
        break