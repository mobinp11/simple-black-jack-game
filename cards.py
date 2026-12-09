import numpy as np
import random

def draw_card():
    column = random.randint(0,12)
    cards = np.array([['2','3','4','5','6','7','8','9','10','J','Q','K','A'],
                    ['2','3','4','5','6','7','8','9','10','10','10','10','11']])


    card = cards[0,column]
    point = cards[1,column]

draw_card()