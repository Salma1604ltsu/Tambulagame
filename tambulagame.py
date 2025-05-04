import random

def start_game():
    host_name = input("Enter your name (host): ")
    print(f"\nWelcome to Tambola game, {host_name}!")

    def player_number():
        while True:
            try:
                p = int(input("Enter number of players (2-10): "))
                if p < 2 or p > 10:
                    raise ValueError("Please enter a valid number between 2 and 10.")
                return p
            except ValueError as e:
                print(e)
                print("Please try again.\n")

    def get_player_names(num_players):
        names = []
        for i in range(num_players):
            name = input(f"Enter name for Player {i+1}: ").strip()
            while not name:
                name = input("Name can't be empty. Please enter a valid name: ").strip()
            names.append(name)
        return names

   
    def generate_player_tickets(num_players):
        return [sorted(random.sample(range(1, 91), 9)) for _ in range(num_players)]

    def generate_called_numbers(num_players):
        total_numbers = num_players * 10
        return random.sample(range(1, 91), total_numbers)

  
    num_players = player_number()
    player_names = get_player_names(num_players)
    tickets = generate_player_tickets(num_players)
    called_numbers = generate_called_numbers(num_players)

  
    print("\n=== Player Tickets ===")
    for name, ticket in zip(player_names, tickets):
        print(f"{name}: {ticket}")

   
    print(f"\n=== Called Numbers ({len(called_numbers)} numbers) ===")
    print(called_numbers)

    while True:
        winner_name = input("\nEnter the winner's name: ").strip()
        if winner_name in player_names:
            print(f"\n Congratulations {winner_name}! You are the winner! ")
            break
        else:
            print("Name not found in player list. Please enter a valid player name.")

    play_again = input("\nWould you like to play again? (yes/no): ").strip().lower()
    if play_again in ('yes', 'y'):
        print("\nRestarting the game...\n")
        start_game()
    else:
        print(f"\nThank you for playing Tambola, {host_name}! Goodbye ")


start_game()
