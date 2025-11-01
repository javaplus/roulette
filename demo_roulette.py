#!/usr/bin/env python3
"""
Quick Start Demo for American Roulette Simulator

This script shows a few example bets to help you get started.
"""

from roulette_simulator import RouletteWheel, Bet, BetType, Color


def demo_bets():
    """Demonstrate different types of bets and their outcomes."""
    print("🎰 American Roulette Simulator - Quick Start Demo")
    print("=" * 55)
    
    wheel = RouletteWheel()
    
    # Simulate a few spins to show different bet types
    demo_scenarios = [
        {
            "bet": Bet(BetType.STRAIGHT, 25, [17]),
            "description": "Straight bet on number 17 ($25)"
        },
        {
            "bet": Bet(BetType.RED, 50),
            "description": "Red color bet ($50)"
        },
        {
            "bet": Bet(BetType.EVEN, 30),
            "description": "Even numbers bet ($30)"
        },
        {
            "bet": Bet(BetType.DOZEN_1, 40),
            "description": "First dozen (1-12) bet ($40)"
        },
        {
            "bet": Bet(BetType.HIGH, 35),
            "description": "High numbers (19-36) bet ($35)"
        }
    ]
    
    bankroll = 1000.0
    
    for i, scenario in enumerate(demo_scenarios, 1):
        print(f"\n--- Demo Spin #{i} ---")
        print(f"Bet: {scenario['description']}")
        print(f"Bankroll before: ${bankroll:.2f}")
        
        # Spin the wheel
        result, color = wheel.spin()
        color_emoji = "🟢" if color == Color.GREEN else "🔴" if color == Color.RED else "⚫"
        print(f"Wheel result: {result} {color_emoji} ({color.value})")
        
        # Check if bet wins
        bet = scenario['bet']
        is_winner = bet.is_winning_bet(result, color)
        
        if is_winner:
            payout = bet.amount * bet.get_payout_ratio()
            print(f"🎉 WINNER! Bet amount: ${bet.amount:.2f}, Payout: ${payout:.2f}")
            bankroll = bankroll - bet.amount + payout
        else:
            print(f"💔 Lost ${bet.amount:.2f}")
            bankroll -= bet.amount
        
        print(f"Bankroll after: ${bankroll:.2f}")
        print(f"Payout ratio for this bet type: {bet.get_payout_ratio()}:1")
    
    print("\n" + "=" * 55)
    print(f"Final bankroll: ${bankroll:.2f}")
    net_result = bankroll - 1000.0
    print(f"Net result: ${net_result:+.2f}")
    
    print("\n🎮 Ready to play the real game? Run:")
    print("   python3 roulette_simulator.py")
    print("\nGood luck! 🍀")


if __name__ == "__main__":
    demo_bets()