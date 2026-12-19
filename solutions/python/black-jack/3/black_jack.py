"""Functions to help play and score a game of blackjack.

How to play blackjack:    https://bicyclecards.com/how-to-play/blackjack/
"Standard" playing cards: https://en.wikipedia.org/wiki/Standard_52-card_deck
"""
special_cards = {
    "A": 1,
    "J": 10,
    "Q": 10,
    "K": 10
}

def value_of_card(card):
    """Determine the scoring value of a card.

    Parameters:
        card (str): The given card.

    Returns:
        int: The value of a given card.  See below for values.

        1.  'J', 'Q', or 'K' (otherwise known as "face cards") = 10
        2.  'A' (ace card) = 1
        3.  '2' - '10' = numerical value.
    """
    ret_val = None
    
    if card in special_cards:
        ret_val = special_cards[card]
    else:
        ret_val = int(card)

    return ret_val


def higher_card(card_one, card_two):
    """Determine which card has a higher value in the hand.

    Parameters:
        card_one (str): First card dealt in the hand.  See below for values.
        card_two (str): Second card dealt in the hand. See below for values.

        1.  'J', 'Q', or 'K' (otherwise known as "face cards") = 10
        2.  'A' (ace card) = 1
        3.  '2' - '10' = numerical value.

    Returns:
        str or tuple: The resulting tuple contains both cards if they are of equal value.
    """
    ret_val = None
    val_one = value_of_card(card_one)
    val_two = value_of_card(card_two)

    if val_one == val_two:
        ret_val = (card_one, card_two)
    elif val_one > val_two:
        ret_val = card_one
    else:
        ret_val = card_two

    return ret_val


def value_of_ace(card_one, card_two):
    """Calculate the most advantageous value for an upcoming ace card.

    Parameters:
        card_one (str): First card dealt in the hand.  See below for values.
        card_two (str): Second card dealt in the hand. See below for values.

        1.  'J', 'Q', or 'K' (otherwise known as "face cards") = 10
        2.  'A' (ace card) = 11 (if already in hand)
        3.  '2' - '10' = numerical value.

    Returns:
        int: Either 1 or 11, which is the value of the upcoming ace card.
    """
    ret_val = None
    
    target = 21
    val_one = value_of_card(card_one)
    val_two = value_of_card(card_two)

    if val_one == 1:
        val_one = 11
    if val_two == 1:
        val_two = 11
    
    if (target - val_one - val_two) >= 11:
        ret_val = 11
    else:
        ret_val = 1
    
    return ret_val

def is_blackjack(card_one, card_two):
    """Determine if the hand is a 'natural' or 'blackjack'.

    Parameters:
        card_one (str): First card dealt in the hand.  See below for values.
        card_two (str): Second card dealt in the hand. See below for values.

        1.  'J', 'Q', or 'K' (otherwise known as "face cards") = 10
        2.  'A' (ace card) = 11 (if already in hand)
        3.  '2' - '10' = numerical value.

    Returns:
        bool: Is the hand is a blackjack (two cards worth 21).
    """
    ret_val = None
    
    if card_one and card_two in special_cards:
        if card_one == card_two:
            ret_val = False
        elif card_one == "A" or card_two == "A":
            ret_val = True
        else:
            ret_val = False
    else:
        ret_val = False

    return ret_val

def can_split_pairs(card_one, card_two):
    """Determine if a player can split their hand into two hands.

    Parameters:
        card_one (str): First card in the hand.
        card_two (str): Second card in the hand.

   Returns:
        bool: Can the hand be split into two pairs? (i.e. cards are of the same value).
    """
    ret_val = None
    
    if value_of_card(card_one) == value_of_card(card_two):
        ret_val = True
    else:
        ret_val = False

    return ret_val

def can_double_down(card_one, card_two):
    """Determine if a blackjack player can place a double down bet.

    Parameters:
        card_one (str): First card in the hand.
        card_two (str): Second card in the hand.

    Returns:
        bool: Can the hand can be doubled down? (i.e. totals 9, 10 or 11 points).
    """
    ret_val = None
    
    if value_of_card(card_one) + value_of_card(card_two) in [9,10,11]:
        ret_val = True
    else:
        ret_val = False
    return ret_val