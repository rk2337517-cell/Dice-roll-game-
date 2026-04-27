import random

def roll_dice():
    return random.randint(1, 6)

def play_game():
    print("🎲 Welcome to the Dice Roll Game!")
    
    while True:
        user_input = input("\nPress Enter to roll the dice (or type 'q' to quit): ")
        
        if user_input.lower() == 'q':
            print("Thanks for playing!")
            break
        
        result = roll_dice()
        print(f"You rolled: {result}")

if __name__ == "__main__":
    play_game()
