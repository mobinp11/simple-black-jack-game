import numpy as np
import random

cards = np.array([['2','3','4','5','6','7','8','9','10','J','Q','K','A'],
                    ['2','3','4','5','6','7','8','9','10','10','10','10','11']])


def draw_card():
    column = random.randint(0,12)
    card = str(cards[0, column])
    point = int(cards[1, column])

    return card, point

if __name__ == '__main__':
    for _ in range(5):
        card, point = draw_card()
        print(f"card: {card} | point: {point}")