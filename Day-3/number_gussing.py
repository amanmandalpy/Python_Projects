import random

def number_guessing_game():
    print("=== Welcome to the Simple Number Guessing Game! ===")
    
    # Step 1: Pick a random number between 1 and 20
    secret = random.randint(1, 20)
    
    # Step 2: Set number of attempts
    attempts = 5
    print("I have chosen a number between 1 and 20.")
    print(f"You have {attempts} attempts to guess it!\n")
    
    # Step 3: Start guessing loop
    while attempts > 0:
        try:
            guess = int(input("Enter your guess: "))
        except ValueError:
            print("❌ Please enter a valid integer.")
            continue  # Ask again without reducing attempts
        
        if guess == secret:
            print(f"🎉 Correct! The number was {secret}. You win!")
            break
        elif guess < secret:
            print("Too low!")
        else:
            print("Too high!")
        
        attempts -= 1
        print(f"Attempts left: {attempts}\n")
    
    # Step 4: If out of attempts
    if attempts == 0:
        print(f"😢 Sorry, you ran out of attempts. The number was {secret}.")

# Run the game
number_guessing_game()
