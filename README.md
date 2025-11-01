# American Roulette Simulator

A comprehensive command-line Python application that simulates an authentic American roulette wheel betting game.

## Features

### Authentic American Roulette Rules
- **38 Pockets**: Numbers 0, 00, and 1-36
- **Correct Colors**: 
  - Green: 0, 00
  - Red: 1,3,5,7,9,12,14,16,18,19,21,23,25,27,30,32,34,36
  - Black: 2,4,6,8,10,11,13,15,17,20,22,24,26,28,29,31,33,35
- **Realistic Wheel Physics**: Uses actual American roulette wheel pocket ordering for random selection

### Betting Options
The simulator supports all major betting types with correct payouts:

#### Inside Bets
- **Straight Bet** (35:1) - Single number
- **Split Bet** (17:1) - Two adjacent numbers
- **Street Bet** (11:1) - Three numbers in a row
- **Corner Bet** (8:1) - Four numbers in a square
- **Five Bet** (6:1) - 0, 00, 1, 2, 3
- **Line Bet** (5:1) - Six numbers (two rows)

#### Outside Bets
- **Red/Black** (1:1) - Color betting
- **Even/Odd** (1:1) - Parity betting
- **High/Low** (1:1) - 1-18 (Low) or 19-36 (High)
- **Dozens** (2:1) - 1st (1-12), 2nd (13-24), 3rd (25-36)
- **Columns** (2:1) - Three vertical columns on the betting layout

### Game Features
- **Bankroll Management**: Track your money throughout the session
- **Statistics Tracking**: Monitor total wagered, won, and net results
- **Spin Counter**: Keep track of how many spins you've played
- **Interactive Interface**: User-friendly command-line interface
- **Input Validation**: Prevents invalid bets and handles errors gracefully

## How to Play

### Starting the Game
1. Run the simulator:
   ```bash
   python3 roulette_simulator.py
   ```

2. Enter your starting bankroll (default is $1000)

3. The game will display the welcome screen with roulette wheel information

### Placing Bets
1. Choose a betting option from the menu (1-6)
2. Follow the prompts for your specific bet type
3. Enter your bet amount (must not exceed your current bankroll)
4. Watch the wheel spin and see the results!

### Menu Options
- **1**: Straight bet (single number) - Enter any number 0-36 or 00
- **2**: Red/Black bet - Choose a color
- **3**: Even/Odd bet - Bet on parity
- **4**: High/Low bet - 1-18 vs 19-36
- **5**: Dozens bet - Choose 1st, 2nd, or 3rd dozen
- **6**: Column bet - Choose column 1, 2, or 3
- **b**: View current bankroll and statistics
- **h**: View betting history
- **0**: Quit the game

### Example Gameplay
```
📋 BETTING OPTIONS:
==========================================
Inside Bets:
  1. Straight (single number) - pays 35:1
  2. Red/Black - pays 1:1
  3. Even/Odd - pays 1:1
  4. High (19-36)/Low (1-18) - pays 1:1
  5. Dozens (1-12, 13-24, 25-36) - pays 2:1
  6. Columns - pays 2:1

Select bet type (1-6, 0 to quit, b for bankroll, h for history): 1

🎯 STRAIGHT BET (Single Number)
Enter a number: 0, 00, or 1-36
Number: 17
Enter bet amount (available: $1000.00): $50

🎡 Spinning the wheel...
🎲 The ball is spinning...

🎯 Result: 17 🔴 (red)
🎉 WINNER! You won $1750.00!
💰 New bankroll: $1750.00
```

## Requirements

- Python 3.6 or higher
- No external dependencies (uses only standard library)

## Installation

1. Download the `roulette_simulator.py` file
2. Make sure you have Python 3 installed
3. Run the game:
   ```bash
   python3 roulette_simulator.py
   ```

## Game Rules

### American Roulette Specifics
- The house edge is 5.26% due to the double zero (00)
- Green numbers (0 and 00) cause all outside bets to lose
- Inside bets only win if the exact number(s) are hit
- Payouts are calculated as: (bet amount × payout ratio)

### Betting Limits
- Minimum bet: $0.01
- Maximum bet: Your current bankroll
- The game prevents you from betting more than you have

### Winning and Losing
- **Win**: Get back your original bet plus winnings
- **Lose**: Lose your original bet amount
- Bankroll is updated after each spin
- Game ends when bankroll reaches $0 or you choose to quit

## Tips for Playing

1. **Understand the Odds**: Outside bets have better odds but lower payouts
2. **Manage Your Bankroll**: Don't bet everything on a single spin
3. **Know When to Stop**: Set win/loss limits for yourself
4. **Practice Different Strategies**: Try various betting combinations
5. **Remember It's Random**: Each spin is independent of previous results

## Technical Details

The simulator uses Python's `random` module with the actual American roulette wheel pocket sequence for authentic randomization. The wheel layout follows the standard American roulette configuration with proper color assignments and betting logic.

Enjoy playing and good luck! 🍀🎰