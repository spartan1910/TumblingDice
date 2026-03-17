import random

class Dice:
    def roll(self):
        die1 = random.randint(1,6)
        die2 = random.randint(1,6)
        total = die1 + die2
        return die1, die2, total

class Player:
    def __init__(self,name):
        self.name = name
        score = 0
    
    def play_turn(self,dice):
        die1, die2, total = dice.roll()
        self.score = total
        print(f"{self.name} rolled {die1} and {die2} (Total: {total})")


class Game:
    def __init__(self):
        self.players = []
        self.dice = Dice()

    def add_players(self):
        print("Enter player name. Press Enter when Done.\n")
        while True:
            name = input("Player name: ")
            if name == "":
                break
            self.players.append(Player(name))

    def play(self):
        if len(self.players) < 2:
            print ("Need at least 2 players")
            return
        
        print("\n🎲 Rolling Dice...")

        for player in self.players:
            player.play_turn(self.dice)
        
        self.determine_winner()

    def determine_winner(self):
        highest_score = max(player.score for player in self.players)
        winners = [p for p in self.players if p.score == highest_score]

        print("\n🏆 Result: ")
        if len(winners) == 1:
            print(f"{winners[0].name} wins with the {highest_score}!")
        else:
            print("Its a tie between:")
            for winner in winners:
                print(winner.name)


if __name__ =="__main__":
    game = Game()
    game.add_players()
    game.play()