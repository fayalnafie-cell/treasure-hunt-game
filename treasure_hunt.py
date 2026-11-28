import random

# START
print("Welcome to the treasure hunting game")
print("The treasure is hidden in a square area.")
print("Your task is to find the X coordinate and the Y coordinate of the treasure,")
print("knowing that the coordinates are between 1 and 9.")
print("Enter X and Y separated by a comma")
print("You have four attempts")

# Generate the hidden treasure location
x_treasure = random.randint(1, 9)
y_treasure = random.randint(1, 9)

attempts = 4
x_expected = 0
y_expected = 0


def get_guess():
    """Ask the user for X,Y and keep asking until the input is valid."""
    while True:
        text = input("Enter X,Y: ")
        parts = text.split(",")
        if len(parts) == 2 and parts[0].strip().isdigit() and parts[1].strip().isdigit():
            x = int(parts[0])
            y = int(parts[1])
            if 1 <= x <= 9 and 1 <= y <= 9:
                return x, y
        print("Invalid input. Enter two numbers between 1 and 9, e.g. 3,7")


def give_hint(name, treasure, guess):
    """Display feedback for one coordinate."""
    if treasure == guess:
        print(f"Great, you guessed the value of {name} correctly")
    elif abs(treasure - guess) <= 3:
        print(f"Your guess for {name}'s value is close")
    else:
        print(f"Your guess for {name}'s value is way off")


while attempts > 0 and (x_treasure != x_expected or y_treasure != y_expected):
    x_expected, y_expected = get_guess()

    give_hint("X", x_treasure, x_expected)
    give_hint("Y", y_treasure, y_expected)

    attempts = attempts - 1

if x_treasure == x_expected and y_treasure == y_expected:
    print(f"Congrats on finding the treasure located at coordinates ({x_treasure}, {y_treasure})")
else:
    print("Your attempts are over")
# END
