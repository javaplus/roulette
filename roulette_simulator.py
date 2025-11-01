#!/usr/bin/env python3
"""
American Roulette Wheel Betting Game Simulator

This simulator implements all standard American roulette rules including:
- 38 pockets (0, 00, 1-36)
- All betting options with correct payouts
- Randomized wheel spin simulation
- Bankroll tracking
"""

import random
import sys
from typing import Dict, List, Tuple, Optional
from enum import Enum


class Color(Enum):
    RED = "red"
    BLACK = "black"
    GREEN = "green"


class RouletteWheel:
    """Represents an American Roulette wheel with 38 pockets."""
    
    def __init__(self):
        # American roulette wheel layout
        self.pockets = list(range(0, 37)) + ['00']  # 0, 1-36, 00
        
        # Define red and black numbers according to standard American roulette
        self.red_numbers = {1, 3, 5, 7, 9, 12, 14, 16, 18, 19, 21, 23, 25, 27, 30, 32, 34, 36}
        self.black_numbers = {2, 4, 6, 8, 10, 11, 13, 15, 17, 20, 22, 24, 26, 28, 29, 31, 33, 35}
        
        # Physical wheel order for realistic simulation
        self.wheel_order = [
            0, 28, 9, 26, 30, 11, 7, 20, 32, 17, 5, 22, 34, 15, 3, 24, 36, 13, 1,
            '00', 27, 10, 25, 29, 12, 8, 19, 31, 18, 6, 21, 33, 16, 4, 23, 35, 14, 2
        ]
    
    def get_color(self, number) -> Color:
        """Get the color of a pocket number."""
        if number == 0 or number == '00':
            return Color.GREEN
        elif number in self.red_numbers:
            return Color.RED
        else:
            return Color.BLACK
    
    def spin(self) -> Tuple[any, Color]:
        """Simulate spinning the roulette wheel."""
        # Add some randomness to simulate physical wheel behavior
        result = random.choice(self.wheel_order)
        color = self.get_color(result)
        return result, color
    
    def is_even(self, number) -> bool:
        """Check if number is even (excludes 0 and 00)."""
        if number == 0 or number == '00':
            return False
        return number % 2 == 0
    
    def is_odd(self, number) -> bool:
        """Check if number is odd (excludes 0 and 00)."""
        if number == 0 or number == '00':
            return False
        return number % 2 == 1


class BetType(Enum):
    # Inside bets
    STRAIGHT = "straight"
    SPLIT = "split"
    STREET = "street"
    CORNER = "corner"
    FIVE = "five"
    LINE = "line"
    
    # Outside bets
    RED = "red"
    BLACK = "black"
    EVEN = "even"
    ODD = "odd"
    HIGH = "high"
    LOW = "low"
    DOZEN_1 = "dozen_1"
    DOZEN_2 = "dozen_2"
    DOZEN_3 = "dozen_3"
    COLUMN_1 = "column_1"
    COLUMN_2 = "column_2"
    COLUMN_3 = "column_3"


class Bet:
    """Represents a single bet on the roulette table."""
    
    def __init__(self, bet_type: BetType, amount: float, numbers: List = None):
        self.bet_type = bet_type
        self.amount = amount
        self.numbers = numbers or []
    
    def get_payout_ratio(self) -> int:
        """Get the payout ratio for this bet type."""
        payout_ratios = {
            BetType.STRAIGHT: 35,
            BetType.SPLIT: 17,
            BetType.STREET: 11,
            BetType.CORNER: 8,
            BetType.FIVE: 6,
            BetType.LINE: 5,
            BetType.RED: 1,
            BetType.BLACK: 1,
            BetType.EVEN: 1,
            BetType.ODD: 1,
            BetType.HIGH: 1,
            BetType.LOW: 1,
            BetType.DOZEN_1: 2,
            BetType.DOZEN_2: 2,
            BetType.DOZEN_3: 2,
            BetType.COLUMN_1: 2,
            BetType.COLUMN_2: 2,
            BetType.COLUMN_3: 2,
        }
        return payout_ratios[self.bet_type]
    
    def is_winning_bet(self, result: any, color: Color) -> bool:
        """Check if this bet wins based on the spin result."""
        if self.bet_type == BetType.STRAIGHT:
            return result in self.numbers
        elif self.bet_type == BetType.SPLIT:
            return result in self.numbers
        elif self.bet_type == BetType.STREET:
            return result in self.numbers
        elif self.bet_type == BetType.CORNER:
            return result in self.numbers
        elif self.bet_type == BetType.FIVE:
            return result in [0, '00', 1, 2, 3]
        elif self.bet_type == BetType.LINE:
            return result in self.numbers
        elif self.bet_type == BetType.RED:
            return color == Color.RED
        elif self.bet_type == BetType.BLACK:
            return color == Color.BLACK
        elif self.bet_type == BetType.EVEN:
            return result != 0 and result != '00' and result % 2 == 0
        elif self.bet_type == BetType.ODD:
            return result != 0 and result != '00' and result % 2 == 1
        elif self.bet_type == BetType.HIGH:
            return isinstance(result, int) and 19 <= result <= 36
        elif self.bet_type == BetType.LOW:
            return isinstance(result, int) and 1 <= result <= 18
        elif self.bet_type == BetType.DOZEN_1:
            return isinstance(result, int) and 1 <= result <= 12
        elif self.bet_type == BetType.DOZEN_2:
            return isinstance(result, int) and 13 <= result <= 24
        elif self.bet_type == BetType.DOZEN_3:
            return isinstance(result, int) and 25 <= result <= 36
        elif self.bet_type == BetType.COLUMN_1:
            return isinstance(result, int) and result % 3 == 1 and result != 0
        elif self.bet_type == BetType.COLUMN_2:
            return isinstance(result, int) and result % 3 == 2 and result != 0
        elif self.bet_type == BetType.COLUMN_3:
            return isinstance(result, int) and result % 3 == 0 and result != 0
        
        return False


class RouletteGame:
    """Main game class that manages the roulette simulation."""
    
    def __init__(self, starting_bankroll: float = 1000.0):
        self.wheel = RouletteWheel()
        self.bankroll = starting_bankroll
        self.total_wagered = 0.0
        self.total_won = 0.0
        self.spins = 0
    
    def display_welcome(self):
        """Display welcome message and game rules."""
        print("=" * 60)
        print("🎲 AMERICAN ROULETTE SIMULATOR 🎲")
        print("=" * 60)
        print(f"Starting bankroll: ${self.bankroll:.2f}")
        print("\nAmerican Roulette includes numbers 0, 00, and 1-36")
        print("Green: 0, 00")
        print("Red: 1,3,5,7,9,12,14,16,18,19,21,23,25,27,30,32,34,36")
        print("Black: 2,4,6,8,10,11,13,15,17,20,22,24,26,28,29,31,33,35")
        print("\nGood luck! 🍀")
        print("-" * 60)
    
    def display_betting_options(self):
        """Display available betting options."""
        print("\n📋 BETTING OPTIONS:")
        print("=" * 40)
        print("Inside Bets:")
        print("  1. Straight (single number) - pays 35:1")
        print("  2. Red/Black - pays 1:1")
        print("  3. Even/Odd - pays 1:1")
        print("  4. High (19-36)/Low (1-18) - pays 1:1")
        print("  5. Dozens (1-12, 13-24, 25-36) - pays 2:1")
        print("  6. Columns - pays 2:1")
        print("\nOther options:")
        print("  0. Quit game")
        print("  b. View bankroll")
        print("  h. View betting history")
    
    def get_bet_from_user(self) -> Optional[Bet]:
        """Get bet from user input."""
        while True:
            choice = input("\nSelect bet type (1-6, 0 to quit, b for bankroll, h for history): ").strip().lower()
            
            if choice == '0':
                return None
            elif choice == 'b':
                self.display_bankroll()
                continue
            elif choice == 'h':
                self.display_history()
                continue
            elif choice == '1':
                return self.get_straight_bet()
            elif choice == '2':
                return self.get_color_bet()
            elif choice == '3':
                return self.get_even_odd_bet()
            elif choice == '4':
                return self.get_high_low_bet()
            elif choice == '5':
                return self.get_dozen_bet()
            elif choice == '6':
                return self.get_column_bet()
            else:
                print("❌ Invalid choice. Please try again.")
    
    def get_bet_amount(self) -> Optional[float]:
        """Get bet amount from user."""
        while True:
            try:
                amount_str = input(f"Enter bet amount (available: ${self.bankroll:.2f}): $")
                amount = float(amount_str)
                
                if amount <= 0:
                    print("❌ Bet amount must be positive.")
                    continue
                
                if amount > self.bankroll:
                    print("❌ Insufficient funds.")
                    continue
                
                return amount
            except ValueError:
                print("❌ Please enter a valid number.")
    
    def get_straight_bet(self) -> Optional[Bet]:
        """Get straight bet (single number) from user."""
        print("\n🎯 STRAIGHT BET (Single Number)")
        print("Enter a number: 0, 00, or 1-36")
        
        while True:
            number_str = input("Number: ").strip()
            
            if number_str == '00':
                number = '00'
                break
            else:
                try:
                    number = int(number_str)
                    if 0 <= number <= 36:
                        break
                    else:
                        print("❌ Number must be 0-36 or 00")
                except ValueError:
                    print("❌ Please enter a valid number or '00'")
        
        amount = self.get_bet_amount()
        if amount is None:
            return None
        
        return Bet(BetType.STRAIGHT, amount, [number])
    
    def get_color_bet(self) -> Optional[Bet]:
        """Get red/black bet from user."""
        print("\n🔴⚫ COLOR BET")
        
        while True:
            color = input("Choose red or black (r/b): ").strip().lower()
            if color in ['r', 'red']:
                bet_type = BetType.RED
                break
            elif color in ['b', 'black']:
                bet_type = BetType.BLACK
                break
            else:
                print("❌ Please enter 'r' for red or 'b' for black")
        
        amount = self.get_bet_amount()
        if amount is None:
            return None
        
        return Bet(bet_type, amount)
    
    def get_even_odd_bet(self) -> Optional[Bet]:
        """Get even/odd bet from user."""
        print("\n🔢 EVEN/ODD BET")
        
        while True:
            choice = input("Choose even or odd (e/o): ").strip().lower()
            if choice in ['e', 'even']:
                bet_type = BetType.EVEN
                break
            elif choice in ['o', 'odd']:
                bet_type = BetType.ODD
                break
            else:
                print("❌ Please enter 'e' for even or 'o' for odd")
        
        amount = self.get_bet_amount()
        if amount is None:
            return None
        
        return Bet(bet_type, amount)
    
    def get_high_low_bet(self) -> Optional[Bet]:
        """Get high/low bet from user."""
        print("\n📊 HIGH/LOW BET")
        print("Low: 1-18, High: 19-36")
        
        while True:
            choice = input("Choose high or low (h/l): ").strip().lower()
            if choice in ['h', 'high']:
                bet_type = BetType.HIGH
                break
            elif choice in ['l', 'low']:
                bet_type = BetType.LOW
                break
            else:
                print("❌ Please enter 'h' for high or 'l' for low")
        
        amount = self.get_bet_amount()
        if amount is None:
            return None
        
        return Bet(bet_type, amount)
    
    def get_dozen_bet(self) -> Optional[Bet]:
        """Get dozen bet from user."""
        print("\n📈 DOZEN BET")
        print("1st Dozen: 1-12")
        print("2nd Dozen: 13-24")
        print("3rd Dozen: 25-36")
        
        while True:
            choice = input("Choose dozen (1/2/3): ").strip()
            if choice == '1':
                bet_type = BetType.DOZEN_1
                break
            elif choice == '2':
                bet_type = BetType.DOZEN_2
                break
            elif choice == '3':
                bet_type = BetType.DOZEN_3
                break
            else:
                print("❌ Please enter 1, 2, or 3")
        
        amount = self.get_bet_amount()
        if amount is None:
            return None
        
        return Bet(bet_type, amount)
    
    def get_column_bet(self) -> Optional[Bet]:
        """Get column bet from user."""
        print("\n📋 COLUMN BET")
        print("Column 1: 1,4,7,10,13,16,19,22,25,28,31,34")
        print("Column 2: 2,5,8,11,14,17,20,23,26,29,32,35")
        print("Column 3: 3,6,9,12,15,18,21,24,27,30,33,36")
        
        while True:
            choice = input("Choose column (1/2/3): ").strip()
            if choice == '1':
                bet_type = BetType.COLUMN_1
                break
            elif choice == '2':
                bet_type = BetType.COLUMN_2
                break
            elif choice == '3':
                bet_type = BetType.COLUMN_3
                break
            else:
                print("❌ Please enter 1, 2, or 3")
        
        amount = self.get_bet_amount()
        if amount is None:
            return None
        
        return Bet(bet_type, amount)
    
    def spin_wheel(self, bet: Bet) -> Tuple[bool, float]:
        """Spin the wheel and determine if bet wins."""
        print("\n🎡 Spinning the wheel...")
        print("🎲 The ball is spinning...")
        
        # Simulate wheel spinning
        import time
        time.sleep(1)
        
        result, color = self.wheel.spin()
        
        # Display result
        color_emoji = "🟢" if color == Color.GREEN else "🔴" if color == Color.RED else "⚫"
        print(f"\n🎯 Result: {result} {color_emoji} ({color.value})")
        
        # Check if bet wins
        is_winner = bet.is_winning_bet(result, color)
        
        if is_winner:
            payout = bet.amount * bet.get_payout_ratio()
            winnings = payout  # Total returned (including original bet)
            print(f"🎉 WINNER! You won ${payout:.2f}!")
        else:
            winnings = 0
            print(f"💔 Sorry, you lost ${bet.amount:.2f}")
        
        # Update bankroll
        self.bankroll -= bet.amount  # Subtract original bet
        self.bankroll += winnings    # Add winnings
        self.total_wagered += bet.amount
        if is_winner:
            self.total_won += winnings
        self.spins += 1
        
        print(f"💰 New bankroll: ${self.bankroll:.2f}")
        
        return is_winner, winnings
    
    def display_bankroll(self):
        """Display current bankroll and statistics."""
        print(f"\n💰 BANKROLL STATUS:")
        print(f"Current balance: ${self.bankroll:.2f}")
        print(f"Total wagered: ${self.total_wagered:.2f}")
        print(f"Total won: ${self.total_won:.2f}")
        net = self.total_won - self.total_wagered
        print(f"Net result: ${net:+.2f}")
        print(f"Spins played: {self.spins}")
    
    def display_history(self):
        """Display betting history summary."""
        self.display_bankroll()
    
    def play(self):
        """Main game loop."""
        self.display_welcome()
        
        while self.bankroll > 0:
            self.display_betting_options()
            
            bet = self.get_bet_from_user()
            if bet is None:
                break
            
            self.spin_wheel(bet)
            
            if self.bankroll <= 0:
                print("\n💸 You're out of money! Game over.")
                break
            
            # Ask if player wants to continue
            while True:
                continue_game = input("\nContinue playing? (y/n): ").strip().lower()
                if continue_game in ['y', 'yes']:
                    break
                elif continue_game in ['n', 'no']:
                    print("Thanks for playing!")
                    return
                else:
                    print("❌ Please enter 'y' or 'n'")
        
        print("\n🎮 FINAL RESULTS:")
        self.display_bankroll()
        print("Thanks for playing American Roulette! 🎰")


def main():
    """Main function to start the game."""
    try:
        print("Welcome to American Roulette Simulator!")
        
        # Get starting bankroll
        while True:
            try:
                starting_amount = input("Enter starting bankroll (default $1000): $").strip()
                if not starting_amount:
                    starting_amount = 1000.0
                else:
                    starting_amount = float(starting_amount)
                
                if starting_amount <= 0:
                    print("❌ Starting amount must be positive.")
                    continue
                
                break
            except ValueError:
                print("❌ Please enter a valid number.")
        
        game = RouletteGame(starting_amount)
        game.play()
        
    except KeyboardInterrupt:
        print("\n\nGame interrupted. Thanks for playing!")
    except Exception as e:
        print(f"\nAn error occurred: {e}")
        print("Thanks for playing!")


if __name__ == "__main__":
    main()