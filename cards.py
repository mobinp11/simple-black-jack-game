import numpy as np

# --- ANSI colors ---
RED   = '\033[91m'      # bright red
BLACK = '\033[30m'      # black (may be invisible on dark terminals)
RESET = '\033[0m'

# --- Card data ---
SUITS = np.array(['♠', '♥', '♦', '♣'])
RANKS = np.array(['2','3','4','5','6','7','8','9','10','J','Q','K','A'])
VALUES = np.array([2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 11])

card_dtype = np.dtype([('name', 'U4'), ('value', 'i4')])


def _colorize(card):
    """Color red suits red, black suits black."""
    if '♥' in card or '♦' in card:
        return f"{RED}{card}{RESET}"
    return f"{BLACK}{card}{RESET}"


def build_deck():
    cards = []
    for suit in SUITS:
        for rank, val in zip(RANKS, VALUES):
            cards.append((f"{rank}{suit}", int(val)))
    deck = np.array(cards, dtype=card_dtype)
    np.random.shuffle(deck)
    return deck


_deck = build_deck()


def draw_card():
    global _deck
    if len(_deck) == 0:
        raise ValueError("Deck is empty! Call reset_deck() to start a new round.")
    top = _deck[0]
    _deck = _deck[1:]
    return _colorize(str(top['name'])), int(top['value'])


def reset_deck():
    global _deck
    _deck = build_deck()


def cards_remaining():
    return len(_deck)


if __name__ == '__main__':
    print(f"Deck size: {cards_remaining()}")
    for _ in range(5):
        card, point = draw_card()
        print(f"card: {card} | point: {point} | remaining: {cards_remaining()}")