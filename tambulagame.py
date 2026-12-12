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
            while not name or name.casefold() in {n.casefold() for n in names}:
                name = input("Use a unique, nonempty name. Please enter a valid name: ").strip()
            names.append(name)
        return names

   
    def generate_player_tickets(num_players):
        return [sorted(random.sample(range(1, 91), 9)) for _ in range(num_players)]

    num_players = player_number()
    player_names = get_player_names(num_players)
    tickets = generate_player_tickets(num_players)
    called_numbers = random.sample(range(1, 91), 90)

  
    print("\n=== Player Tickets ===")
    for name, ticket in zip(player_names, tickets):
        print(f"{name}: {ticket}")

   
    drawn = set()
    for number in called_numbers:
        drawn.add(number)
        winners = [name for name, ticket in zip(player_names, tickets)
                   if drawn.issuperset(ticket)]
        if winners:
            print("Numbers called:", called_numbers[:len(drawn)])
            print("Full house:", ", ".join(winners))
            return winners


if __name__ == "__main__":
    while True:
        start_game()
        if input("Play again? (yes/no): ").strip().lower() not in ("yes", "y"):
            break
