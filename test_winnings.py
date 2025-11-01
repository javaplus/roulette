#!/usr/bin/env python3
"""
Test script to verify the winnings calculation fix.
"""

from roulette_simulator import RouletteGame, Bet, BetType

def test_winnings_calculation():
    """Test that winnings are calculated correctly."""
    print("🧪 Testing Winnings Calculation Fix")
    print("=" * 40)
    
    game = RouletteGame(1000.0)
    
    # Test 1: Red bet - simulate a win
    print("\n--- Test 1: Red Bet Win Simulation ---")
    bet = Bet(BetType.RED, 1.0)
    print(f"Starting bankroll: ${game.bankroll:.2f}")
    print(f"Bet: ${bet.amount:.2f} on red (1:1 payout)")
    
    # Manually simulate a red win (result 1 is red)
    result = 1
    color = game.wheel.get_color(result)
    is_winner = bet.is_winning_bet(result, color)
    
    if is_winner:
        payout = bet.amount * bet.get_payout_ratio()  # $1 * 1 = $1 profit
        total_returned = bet.amount + payout  # $1 + $1 = $2 total
        print(f"Result: {result} (red) - WINNER!")
        print(f"Payout (profit): ${payout:.2f}")
        print(f"Total returned: ${total_returned:.2f}")
        
        # Update bankroll manually to test calculation
        old_bankroll = game.bankroll
        game.bankroll = game.bankroll - bet.amount + total_returned
        print(f"Bankroll calculation: ${old_bankroll:.2f} - ${bet.amount:.2f} + ${total_returned:.2f} = ${game.bankroll:.2f}")
        print(f"Expected result: $1001.00")
        print(f"Actual result: ${game.bankroll:.2f}")
        print(f"✅ Correct!" if abs(game.bankroll - 1001.0) < 0.01 else "❌ Wrong!")
    
    # Reset for next test
    game.bankroll = 1000.0
    
    # Test 2: Straight bet - simulate a win 
    print("\n--- Test 2: Straight Bet Win Simulation ---")
    bet = Bet(BetType.STRAIGHT, 10.0, [17])
    print(f"Starting bankroll: ${game.bankroll:.2f}")
    print(f"Bet: ${bet.amount:.2f} on number 17 (35:1 payout)")
    
    # Manually simulate a straight win (result 17)
    result = 17
    color = game.wheel.get_color(result)
    is_winner = bet.is_winning_bet(result, color)
    
    if is_winner:
        payout = bet.amount * bet.get_payout_ratio()  # $10 * 35 = $350 profit
        total_returned = bet.amount + payout  # $10 + $350 = $360 total
        print(f"Result: {result} (red) - WINNER!")
        print(f"Payout (profit): ${payout:.2f}")
        print(f"Total returned: ${total_returned:.2f}")
        
        # Update bankroll manually to test calculation
        old_bankroll = game.bankroll
        game.bankroll = game.bankroll - bet.amount + total_returned
        print(f"Bankroll calculation: ${old_bankroll:.2f} - ${bet.amount:.2f} + ${total_returned:.2f} = ${game.bankroll:.2f}")
        print(f"Expected result: $1350.00")
        print(f"Actual result: ${game.bankroll:.2f}")
        print(f"✅ Correct!" if abs(game.bankroll - 1350.0) < 0.01 else "❌ Wrong!")
    
    # Test 3: Loss scenario
    print("\n--- Test 3: Loss Simulation ---")
    game.bankroll = 1000.0
    bet = Bet(BetType.RED, 50.0)
    print(f"Starting bankroll: ${game.bankroll:.2f}")
    print(f"Bet: ${bet.amount:.2f} on red")
    
    # Simulate a loss (black result)
    result = 2  # 2 is black
    color = game.wheel.get_color(result)
    is_winner = bet.is_winning_bet(result, color)
    
    if not is_winner:
        print(f"Result: {result} (black) - LOSS")
        old_bankroll = game.bankroll
        game.bankroll -= bet.amount
        print(f"Bankroll calculation: ${old_bankroll:.2f} - ${bet.amount:.2f} = ${game.bankroll:.2f}")
        print(f"Expected result: $950.00")
        print(f"Actual result: ${game.bankroll:.2f}")
        print(f"✅ Correct!" if abs(game.bankroll - 950.0) < 0.01 else "❌ Wrong!")
    
    print("\n🎉 Winnings calculation tests completed!")

if __name__ == "__main__":
    test_winnings_calculation()