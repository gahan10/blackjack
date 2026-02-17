#In this game, the value of aces can be 1 or 11 depending what the user want it to be
#This is 2 player game...one player and one computer...first the computer put 2 cards on the table
#one face front and one face down, then player puts 2 cards face up
#whoever gets close to 21 wins....if they bust ie goes above 21, they lose.

import random
suits = ('Heart','Sapdes','Diamond', 'Clubs')
ranks = ('Two', 'Three', 'Four', 'Five', 'Six', 'Seven', 'Eight', 'Nine', 'Ten', 'Jack', 'Queen', 'King', 'Ace')
values = {'Two':2, 'Three':3, 'Four':4, 'Five':5, 'Six':6, 'Seven':7, 'Eight':8, 'Nine':9, 'Ten':10, 'Jack':10, 'Queen':10, 'King':10, 'Ace':11}

playing = True

class Card():
    def __init__(self, suit, rank ):
        self.suit = suit
        self.rank = rank

    def __str__(self):
        return self.rank+ " of " +self.suit
    
class Deck():
    def __init__(self):
        self.deck = []
        for suit in suits:
            for rank in ranks:
                self.deck.append(Card(suit, rank))
        
    def __str__(self):
        deck_comp = ''
        for card in self.deck:
            deck_comp += '\n' + card.__str__()
        return "The deck has : " + deck_comp

    def shuffle(self):
        random.shuffle(self.deck)

    def deal(self):
        single_card = self.deck.pop()
        return single_card
    
# test_deck = Deck()
# test_deck.shuffle()
# print(test_deck)

class Hand:
    def __init__(self):
        self.cards = []
        self.value = 0
        self.aces = 0 

    def add_card(self, card):
        #card passed in
        #from deck.deal() ---> single_card(suit,rank)
        self.cards.append(card)
        self.value += values[card.rank]
        #track aces
        if card.rank == 'Ace':
            self.aces += 1

    def adjust_for_ace(self):
        #if total value > 21 and i still have an ace
        #then change my ace to be a 1 instead of 11
        while self.value > 21 and self.aces > 0:
            self.value -= 10
            self.aces -= 1

class Chips:
    def __init__(self, total=100):
        self.total = total
        self.bet = 0
    def win_bet(self):
        self.total += self.bet
    def lose_bet(self):
        self.total -= self.bet

#func for taking bets
def take_bet(chips):
    while True:
        try:
            chips.bet = int(input("How many chips would you like to bet? "))
        except:
            print("Sorry please provide an integer..")
        else:
            if chips.bet > chips.total:
                print(f"Sorry, you don't have enough chips! You have {chips.total}")
            else:
                break
        
#func for taking hits(Either player can take hits until they bust)
def hit(deck, hand):
    single_card = deck.deal()
    hand.add_card(single_card)
    hand.adjust_for_ace()

#func to prompting the player to hit or stand
def hit_or_stand(deck, hand):
    global playing #to control while loop

    while True:
        x = input("Hit or Stand? Enter h or s: ")
        if x[0].lower() == 'h':
            hit(deck, hand)
        elif x[0].lower() == 's':
            print("Player Stands, Dealer's Turn..")
            playing = False
        else:
            print("Sorry, I didn't understand that, please enter 'h' or 's' only! ")
            continue
        break

#func to display cards
def show_some(player, dealer):
    #dealer.card[0] will be hidden
    #show only one of dealers card
    print("\n Dealer's Hand : ")
    print("First card hidden!")
    print(dealer.cards[1])

    #Show both cards of players hand
    print("\n Player's Hand : ")
    for card in player.cards:
        print(card)

def show_all(player, dealer):
    #show all dealers card
    print("\n Dealer's Hand : ")
    for card in dealer.cards:
        print(card)
    #calculate and display value [Jack + King = 20]
    print(f"Value of Dealer's Hand is: {dealer.value}")

    #show all players cards
    print("\n Player's Hand: ")
    for card in player.cards:
        print(card)

    print(f"Value of Player's Hand is: {player.value}")

#Func to handle and of game scenarios
def player_busts(player, dealer, chips):
    print("BUST PLAYER!")
    chips.lose_bet()

def player_wins(player, dealer, chips):
    print("Player WINS!")
    chips.win_bet()

def dealer_busts(player, dealer, chips):
    print("PLAYER WINS! DEALER BUSTED!")
    chips.win_bet()

def dealer_wins(player, dealer, chips):
    print("Dealer WINS!")
    chips.lose_bet()

def push(player, dealer):
    print("Dealer and Player TIE!! PUSH")

############################################
#GAME LOGIC

while True:
    print("***WELCOME TO BLACKJACK***")
    #Create & shuffle the deck, deal 2 cards to each player
    deck = Deck()
    deck.shuffle()

    player_hand = Hand()
    player_hand.add_card(deck.deal())
    player_hand.add_card(deck.deal())

    dealer_hand = Hand()
    dealer_hand.add_card(deck.deal())
    dealer_hand.add_card(deck.deal())

    #Set up the players chips
    player_chips = Chips()

    #Prompt the player for their bet
    take_bet(player_chips)

    #Show cards (but keep 1 dealer card hidden)
    show_some(player_hand, dealer_hand)

    while playing: #recall this variable from hit or stand func
        
        #prompt for player to hit or stand
        hit_or_stand(deck, player_hand)

        #Show cards(but keep 1 dealers card hidden)
        show_some(player_hand, dealer_hand)

        #If players hand exceeds 21, run player_busts() and break
        if player_hand.value > 21:
            player_busts(player_hand, dealer_hand, player_chips)
            break

    #If player hasn't busted, play dealer's hand until dealer reaches 17
    if player_hand.value <= 21:

        while dealer_hand.value < player_hand.value:
            hit(deck, dealer_hand)

        #show all cards
        show_all(player_hand, dealer_hand)

        #Run diff winning scenarios
        if dealer_hand.value > 21:
            dealer_busts(player_hand, dealer_hand, player_chips)
        elif dealer_hand.value > player_hand.value:
            dealer_wins(player_hand, dealer_hand, player_chips)
        elif dealer_hand.value < player_hand.value:
            player_wins(player_hand, dealer_hand, player_chips)
        else:
            push(player_hand, dealer_hand)

    #Inform Player of their chips total
    print(f"\n Player total chips are at: {player_chips.total}")

    #Ask to play again
    new_game = input("Would you like to play another hand? y/n : ")
    if new_game[0].lower() == 'y':
        playing = True
        continue
    else:
        print("Thank You for playing")
        break