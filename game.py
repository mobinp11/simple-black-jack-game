from cards import draw_card


def hand_value(hand):
    """Calculate hand score, handling Aces flexibly (11 or 1)."""
    total = sum(p for _, p in hand)
    aces = sum(1 for c, _ in hand if c == 'A')
    while total > 21 and aces > 0:
        total -= 10
        aces -= 1
    return total


def show_hand(hand):
    """Format a hand like: Q, 3, A"""
    return ", ".join(card for card, _ in hand)


# --- Initial deal ---
player_cards = [draw_card(), draw_card()]
pc_cards = [draw_card(), draw_card()]

print(f"Your cards: {show_hand(player_cards)} | Score: {hand_value(player_cards)}")
print(f"Dealer's up card: {show_hand([pc_cards[0]])}")

# --- Player's turn ---
while hand_value(player_cards) < 21:
    choice = input("Hit or stand? (h=hit, s=stand): ").strip().lower()
    if choice == 'h':
        card = draw_card()
        player_cards.append(card)
        print(f"You drew: {show_hand([card])} | Score: {hand_value(player_cards)}")
    elif choice == 's':
        break
    else:
        print("Invalid input")

player_score = hand_value(player_cards)

# --- Check if player busted ---
if player_score > 21:
    print(f"Bust! You lose. Your score: {player_score}")
else:
    # --- Dealer's turn ---
    while hand_value(pc_cards) <= player_score and hand_value(pc_cards) < 21:
        card = draw_card()
        pc_cards.append(card)
        print(f"Dealer drew: {show_hand([card])}")

    pc_score = hand_value(pc_cards)
    print(f"\nYour score: {player_score} | Dealer score: {pc_score}")

    # --- Compare ---
    if pc_score > 21:
        print("Dealer busted! You win! 🎉")
    elif player_score > pc_score:
        print("You win! 🎉")
    elif player_score < pc_score:
        print("You lose 😢")
    else:
        print("Push (tie)! 🤝")