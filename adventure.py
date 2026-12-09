"""A small command-line choose-your-own-adventure game."""


def choose(prompt, options):
    """Return one of the numbered options, retrying invalid input."""
    print(f"\n{prompt}")
    for number, text in options.items():
        print(f"  {number}. {text}")

    while True:
        answer = input("> ").strip()
        if answer in options:
            return answer
        print(f"Please enter a number from 1 to {len(options)}.")


def show_status(inventory, score):
    items = ", ".join(inventory) if inventory else "empty"
    print(f"\nInventory: {items} | Score: {score}")


def main():
    print("THE LOST CROWN")
    print("Find the crown hidden beyond the Whispering Woods.")

    inventory = []
    score = 0

    gear = choose(
        "Before you leave, choose one item to bring:",
        {"1": "a sturdy rope", "2": "a lantern", "3": "a trail map"},
    )
    starting_items = {"1": "rope", "2": "lantern", "3": "map"}
    inventory.append(starting_items[gear])
    score += 1
    show_status(inventory, score)

    route = choose(
        "At the edge of the woods, which way do you go?",
        {"1": "cross the rushing river", "2": "enter a dark cave", "3": "climb the mountain trail"},
    )
    matching_routes = {"1": "rope", "2": "lantern", "3": "map"}
    if inventory[0] != matching_routes[route]:
        print("\nYou chose a route you were not prepared for. The wilderness wins this time.")
        show_status(inventory, score)
        print("ENDING: LOST")
        return

    print("\nYour gear gets you safely through the route.")
    score += 2
    show_status(inventory, score)

    fox = choose(
        "A fox with a thorn in its paw blocks the path:",
        {"1": "help the fox", "2": "walk past", "3": "chase it away"},
    )
    if fox == "1":
        inventory.append("lucky charm")
        score += 2
        print("The grateful fox gives you a lucky charm.")
    elif fox == "2":
        score += 1
        print("You continue on without disturbing the fox.")
    else:
        score -= 1
        print("The fox vanishes, and you lose precious time.")
    show_status(inventory, score)

    gate = choose(
        "An ancient gate bars the entrance to the crown's chamber:",
        {"1": "use the lucky charm", "2": "solve the gate's riddle", "3": "force the gate"},
    )
    if gate == "1":
        if "lucky charm" not in inventory:
            print("\nYou have no charm to offer. The gate stays shut as night falls.")
            show_status(inventory, score)
            print("ENDING: LOST")
            return
        print("\nThe charm glows, and the gate swings open.")
        score += 2
    elif gate == "2":
        answer = choose(
            'The gate asks: "What has keys but opens no locks?"',
            {"1": "a piano", "2": "a river", "3": "a mountain"},
        )
        if answer != "1":
            print("\nThe gate rejects your answer and seals the way.")
            show_status(inventory, score)
            print("ENDING: LOST")
            return
        print("\nThe gate recognizes the answer and opens.")
        score += 2
    else:
        print("\nThe gate does not budge, and its noise wakes the stone guardians.")
        show_status(inventory, score)
        print("ENDING: LOST")
        return
    show_status(inventory, score)

    treasure = choose(
        "The crown rests on a pedestal. What do you do?",
        {"1": "take the crown", "2": "leave safely with your story", "3": "grab the cursed idol beside it"},
    )
    if treasure == "3":
        print("\nThe idol curses you, and the chamber seals forever.")
        ending = "LOST"
    elif treasure == "1" and score < 5:
        print("\nThe crown's guardians judge you unworthy and send you back empty-handed.")
        ending = "LOST"
    else:
        if treasure == "1":
            inventory.append("lost crown")
            score += 3
            print("\nYou claim the crown and escape the chamber. The kingdom is saved!")
        else:
            print("\nYou make it home safely, wiser for the adventure.")
        ending = "WON"

    show_status(inventory, score)
    print(f"ENDING: {ending}")


if __name__ == "__main__":
    main()
