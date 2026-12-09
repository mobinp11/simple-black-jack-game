import numpy as np
import random

column = random.randint(0,12)
cards = np.array([['2','3','4','5','6','7','8','9','10','J','Q','K','A'],
                 ['2','3','4','5','6','7','8','9','10','10','10','10','11']])

print(column)
card = cards[0,12]
print(card)
point = cards[1,12]
print(point)