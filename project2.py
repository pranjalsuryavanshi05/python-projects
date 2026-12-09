import random
import string

# Function for Number Guessing Game
def number_game():

    print("\n--- Number Guessing Game ---")

    # Generate a random number between 1 and 100
    number = random.randint(1, 100)

    # Count attempts and set initial score
    attempts = 0
    score = 100

    # Repeat until the correct number is guessed
    while True:
        try:
            guess = int(input("Guess a number between 1 and 100: "))
            attempts += 1

            # Check if the guessed number is correct
            if guess == number:
                print("Congratulations! You guessed the correct number.")
                print("Total attempts:", attempts)
                print("Your score:", max(score, 0))
                break

            # Check if the guess is smaller
            elif guess < number:
                print("Your guess is too low!")

            # If the guess is greater
            else:
                print("Your guess is too high!")

            # Reduce score for wrong attempts
            score -= 10

        except ValueError:
            print("Please enter a valid number.")


# Function for Word Counter
def word_counter():

    print("\n--- Word Counter ---")

    # Get file name from the user
    filename = input("Enter text file name: ")

    try:
        # Open and read the text file
        with open(filename, "r") as file:
            text = file.read()

        # Convert text into lowercase words
        words = text.lower().split()

        # Display total number of words
        print("Total words:", len(words))

        # Create an empty dictionary
        word_count = {}

        # Count frequency of each word
        for word in words:

            # Remove punctuation marks
            word = word.strip(string.punctuation)

            if word:
                if word in word_count:
                    word_count[word] += 1
                else:
                    word_count[word] = 1

        # Display word frequency
        print("\nWord Frequency:")

        for word, count in word_count.items():
            print(word, ":", count)

    # Handle file not found error
    except FileNotFoundError:
        print("File not found! Please check the file name.")


# Main menu of the program
while True:

    print("\n==========================")
    print("1. Number Guessing Game")
    print("2. Word Counter")
    print("3. Exit")
    print("==========================")

    # Get user's choice
    choice = input("Enter your choice: ")

    # Start number guessing game
    if choice == "1":
        number_game()

    # Start word counter
    elif choice == "2":
        word_counter()

    # Exit the program
    elif choice == "3":
        print("Thank you for playing!")
        break

    # Handle invalid menu choice
    else:
        print("Invalid choice! Try again.")