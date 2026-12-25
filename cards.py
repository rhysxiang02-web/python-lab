from itertools import product
from random import shuffle


class Card:
    def __init__(self, rank, suit):
        self.rank = rank
        self.suit = suit

    def __str__(self):
        return self.rank + self.suit


def new_deck():
    ranks = "A 2 3 4 5 6 7 8 9 10 J Q K".split()
    deck = [Card(r, s) for r, s in product(ranks, "♠♥♦♣")]
    shuffle(deck)
    return deck


def hand_value(hand):
    total = 0
    aces = 0
    for card in hand:
        if card.rank == "A":
            total += 11
            aces += 1
        elif card.rank in ("J", "Q", "K"):
            total += 10
        else:
            total += int(card.rank)
    while total > 21 and aces:
        total -= 10
        aces -= 1
    return total
