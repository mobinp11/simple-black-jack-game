# 🃏 Blackjack (21) — Terminal Edition

A simple, clean, terminal-based **Blackjack** game written in Python with **NumPy**.

> 🎴 Real 52-card deck · ♥♦ Colored suits · 🂡 Smart Ace handling

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-2.x-013243?logo=numpy&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Playable-brightgreen)

---

## 🎮 Demo

```
Your cards: Q♥, 3♣ | Score: 13
Dealer's up card: K♠
Hit or stand? (h=hit, s=stand): h
You drew: A♦ | Score: 14
Hit or stand? (h=hit, s=stand): h
You drew: 9♠ | Score: 23
Bust! You lose. Your score: 23
```

---

## ✨ Features

- 🎲 **Real 52-card deck** — 4 suits × 13 ranks, shuffled every round
- 🚫 **No duplicate cards** — drawn cards are removed from the deck
- 🎨 **Colored suits** — ♥ ♦ in red, ♠ ♣ in default color
- 🂡 **Smart Ace handling** — automatically counts as 11 or 1 to avoid bust
- 🧠 **Strategic dealer** — draws until it beats the player (or busts)
- 📦 **Zero dependencies** except NumPy
- 🖥️ **Pure terminal** — no GUI, no frameworks, just Python

---

## 📋 Requirements

- Python **3.10+**
- NumPy **2.x**

Install dependencies:

```bash
pip install -r requirements.txt
```

`requirements.txt`:
```
numpy>=2.0
```

---

## 🚀 Usage

Clone the repo:

```bash
git clone https://github.com/mobinp11/simple-black-jack-game.git
cd blackjack
```

Run the game:

```bash
python game.py
```

That's it. 🎉

---

## 🕹️ How to Play

| Key | Action |
|-----|--------|
| `h` | **Hit** — draw another card |
| `s` | **Stand** — end your turn |

### Rules

- Both player and dealer start with **2 cards**.
- The goal is to get as close to **21** as possible without going over.
- **Aces** count as `11` or `1` — whichever keeps you under 21.
- **Face cards** (`J`, `Q`, `K`) are worth `10`.
- If you go over 21 → **Bust!** You lose.
- If the dealer goes over 21 → **You win!**
- Otherwise, the higher score wins. Equal scores = **Push (tie)**.

---

## 📁 Project Structure

```
blackjack/
├── cards.py           # Deck building, shuffling, drawing, coloring
├── game.py            # Game loop, hand scoring, win/lose logic
├── requirements.txt   # Dependencies (just NumPy)
└── README.md          # You are here
```

### `cards.py` — the deck

- `build_deck()` — builds and shuffles a 52-card structured array
- `draw_card()` — pops the top card, returns `(colored_name, value)`
- `reset_deck()` — reshuffles for a new round
- `cards_remaining()` — how many cards are left

### `game.py` — the game

- `hand_value(hand)` — computes the score with flexible Ace handling
- `show_hand(hand)` — formats a hand for pretty printing

---

## 🧠 How the Ace Logic Works

A hand like `A, A, 9` could be:

- `11 + 11 + 9 = 31` → 💥 bust
- `11 + 1 + 9 = 21` → ✅ perfect

The `hand_value` function starts by counting every Ace as `11`, then **subtracts 10** for each Ace while the total is over 21:

```python
def hand_value(hand):
    total = sum(p for _, p in hand)
    aces = sum(1 for c, _ in hand if 'A' in c)
    while total > 21 and aces > 0:
        total -= 10
        aces -= 1
    return total
```

This works for any number of Aces — `A, A, A, A` correctly scores as `14`, not `44`.

---

## 🗺️ Roadmap

- [x] Working Blackjack with 52-card deck
- [x] Colored suits
- [x] Flexible Ace scoring
- [x] Dealer AI (draw until surpassing player)
- [ ] Multi-round play (bankroll / betting)
- [ ] Natural Blackjack (3:2 payout)
- [ ] Double down
- [ ] Split hands
- [ ] Save/load game state

---

## 🤝 Contributing

Pull requests are welcome! For major changes, please open an issue first.

1. Fork the repo
2. Create a branch (`git checkout -b feature/my-feature`)
3. Commit your changes (`git commit -m 'Add my feature'`)
4. Push (`git push origin feature/my-feature`)
5. Open a Pull Request

---

## 📜 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgements

- [NumPy](https://numpy.org/) — for the structured arrays and shuffling
- Every casino movie ever — for the inspiration 🎰

---

<p align="center">
  Made with ❤️ and a lot of ☕
</p>
