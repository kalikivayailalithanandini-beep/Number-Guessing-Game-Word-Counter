import random
import string

def number_guessing_game():
    number = random.randint(1, 100)
    attempts = 0
    score = 100

    print("\nWelcome to Number Guessing Game!")
    print("Guess a number between 1 and 100.")

    while True:
        guess = int(input("Enter your guess: "))
        attempts += 1

        if guess == number:
            print("Congratulations! You guessed correctly!")
            print("Total attempts:", attempts)
            print("Your score:", max(0, score - (attempts - 1) * 10))
            break

        elif guess < number:
            print("Too low! Try again.")

        else:
            print("Too high! Try again.")

def word_counter():
    print("\nWelcome to Word Counter!")

    filename = input("Enter text file name: ")

    try:
        with open(filename, "r") as file:
            text = file.read()

        words = text.lower().split()

        print("\nTotal words:", len(words))
        print("\nWord Frequency:")

        frequency = {}

        for word in words:
            word = word.strip(string.punctuation)
            if word:
                frequency[word] = frequency.get(word, 0) + 1

        for word, count in frequency.items():
            print(word, ":", count)

    except FileNotFoundError:
        print("File not found!")

def main():
    while True:
        print("\n===== PROJECT 02 =====")
        print("1. Number Guessing Game")
        print("2. Word Counter")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            number_guessing_game()

        elif choice == "2":
            word_counter()

        elif choice == "3":
            print("Thank you for using the program!")
            break

        else:
            print("Invalid choice! Try again.")


main()