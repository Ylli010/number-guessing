import random

secret_number = random.randint(1, 10)
print("Ich habe mir eine Zahl zwischen 1 und 10 ausgedacht.")

guess = int(input("Rate die Zahl: "))

while guess != secret_number:
    print("Falsch!")
    guess = int(input("Versuch es nochmal: "))

print("Super, du hast gewonnen! 🏆")