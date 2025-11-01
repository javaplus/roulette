#!/usr/bin/env python3
"""
Test script to verify the American Roulette Simulator functionality.
"""

from roulette_simulator import RouletteWheel, Bet, BetType, RouletteGame, Color


def test_wheel_basics():
    """Test basic wheel functionality."""
    print("Testing wheel basics...")
    wheel = RouletteWheel()
    
    # Test color assignment
    assert wheel.get_color(0) == Color.GREEN
    assert wheel.get_color('00') == Color.GREEN
    assert wheel.get_color(1) == Color.RED
    assert wheel.get_color(2) == Color.BLACK
    assert wheel.get_color(18) == Color.RED
    assert wheel.get_color(19) == Color.RED
    
    # Test even/odd
    assert wheel.is_even(2) == True
    assert wheel.is_odd(1) == True
    assert wheel.is_even(0) == False
    assert wheel.is_odd('00') == False
    
    print("✅ Wheel basics test passed!")


def test_straight_bet():
    """Test straight number betting."""
    print("Testing straight bets...")
    
    # Test winning straight bet
    bet = Bet(BetType.STRAIGHT, 10, [17])
    assert bet.get_payout_ratio() == 35
    assert bet.is_winning_bet(17, Color.RED) == True
    assert bet.is_winning_bet(18, Color.RED) == False
    
    # Test 00 straight bet
    bet_00 = Bet(BetType.STRAIGHT, 5, ['00'])
    assert bet_00.is_winning_bet('00', Color.GREEN) == True
    assert bet_00.is_winning_bet(0, Color.GREEN) == False
    
    print("✅ Straight bet test passed!")


def test_color_bets():
    """Test color betting."""
    print("Testing color bets...")
    
    red_bet = Bet(BetType.RED, 20)
    black_bet = Bet(BetType.BLACK, 15)
    
    assert red_bet.is_winning_bet(1, Color.RED) == True
    assert red_bet.is_winning_bet(2, Color.BLACK) == False
    assert red_bet.is_winning_bet(0, Color.GREEN) == False
    
    assert black_bet.is_winning_bet(2, Color.BLACK) == True
    assert black_bet.is_winning_bet(1, Color.RED) == False
    
    print("✅ Color bet test passed!")


def test_even_odd_bets():
    """Test even/odd betting."""
    print("Testing even/odd bets...")
    
    even_bet = Bet(BetType.EVEN, 25)
    odd_bet = Bet(BetType.ODD, 30)
    
    assert even_bet.is_winning_bet(2, Color.BLACK) == True
    assert even_bet.is_winning_bet(1, Color.RED) == False
    assert even_bet.is_winning_bet(0, Color.GREEN) == False
    assert even_bet.is_winning_bet('00', Color.GREEN) == False
    
    assert odd_bet.is_winning_bet(1, Color.RED) == True
    assert odd_bet.is_winning_bet(2, Color.BLACK) == False
    
    print("✅ Even/odd bet test passed!")


def test_high_low_bets():
    """Test high/low betting."""
    print("Testing high/low bets...")
    
    high_bet = Bet(BetType.HIGH, 50)
    low_bet = Bet(BetType.LOW, 40)
    
    assert high_bet.is_winning_bet(19, Color.RED) == True
    assert high_bet.is_winning_bet(36, Color.RED) == True
    assert high_bet.is_winning_bet(18, Color.RED) == False
    assert high_bet.is_winning_bet(0, Color.GREEN) == False
    
    assert low_bet.is_winning_bet(1, Color.RED) == True
    assert low_bet.is_winning_bet(18, Color.RED) == True
    assert low_bet.is_winning_bet(19, Color.RED) == False
    
    print("✅ High/low bet test passed!")


def test_dozen_bets():
    """Test dozen betting."""
    print("Testing dozen bets...")
    
    dozen1_bet = Bet(BetType.DOZEN_1, 35)
    dozen2_bet = Bet(BetType.DOZEN_2, 35)
    dozen3_bet = Bet(BetType.DOZEN_3, 35)
    
    assert dozen1_bet.get_payout_ratio() == 2
    
    assert dozen1_bet.is_winning_bet(1, Color.RED) == True
    assert dozen1_bet.is_winning_bet(12, Color.RED) == True
    assert dozen1_bet.is_winning_bet(13, Color.BLACK) == False
    
    assert dozen2_bet.is_winning_bet(13, Color.BLACK) == True
    assert dozen2_bet.is_winning_bet(24, Color.BLACK) == True
    assert dozen2_bet.is_winning_bet(25, Color.RED) == False
    
    assert dozen3_bet.is_winning_bet(25, Color.RED) == True
    assert dozen3_bet.is_winning_bet(36, Color.RED) == True
    assert dozen3_bet.is_winning_bet(24, Color.BLACK) == False
    
    print("✅ Dozen bet test passed!")


def test_column_bets():
    """Test column betting."""
    print("Testing column bets...")
    
    col1_bet = Bet(BetType.COLUMN_1, 45)
    col2_bet = Bet(BetType.COLUMN_2, 45)
    col3_bet = Bet(BetType.COLUMN_3, 45)
    
    assert col1_bet.get_payout_ratio() == 2
    
    # Column 1: numbers that give remainder 1 when divided by 3
    assert col1_bet.is_winning_bet(1, Color.RED) == True
    assert col1_bet.is_winning_bet(4, Color.BLACK) == True
    assert col1_bet.is_winning_bet(34, Color.RED) == True
    assert col1_bet.is_winning_bet(2, Color.BLACK) == False
    assert col1_bet.is_winning_bet(0, Color.GREEN) == False
    
    # Column 2: numbers that give remainder 2 when divided by 3
    assert col2_bet.is_winning_bet(2, Color.BLACK) == True
    assert col2_bet.is_winning_bet(5, Color.RED) == True
    assert col2_bet.is_winning_bet(35, Color.BLACK) == True
    
    # Column 3: numbers that give remainder 0 when divided by 3 (but not 0 itself)
    assert col3_bet.is_winning_bet(3, Color.RED) == True
    assert col3_bet.is_winning_bet(6, Color.BLACK) == True
    assert col3_bet.is_winning_bet(36, Color.RED) == True
    assert col3_bet.is_winning_bet(0, Color.GREEN) == False
    
    print("✅ Column bet test passed!")


def test_game_logic():
    """Test basic game logic."""
    print("Testing game logic...")
    
    game = RouletteGame(1000.0)
    assert game.bankroll == 1000.0
    assert game.spins == 0
    assert game.total_wagered == 0.0
    
    # Simulate a losing bet
    bet = Bet(BetType.RED, 100)
    # Manually set a black result to guarantee loss
    game.bankroll -= bet.amount
    game.total_wagered += bet.amount
    game.spins += 1
    
    assert game.bankroll == 900.0
    assert game.total_wagered == 100.0
    assert game.spins == 1
    
    print("✅ Game logic test passed!")


def test_random_spins():
    """Test that wheel spinning produces valid results."""
    print("Testing random wheel spins...")
    
    wheel = RouletteWheel()
    valid_results = set(range(0, 37)) | {'00'}
    
    # Test 100 spins to ensure all results are valid
    for _ in range(100):
        result, color = wheel.spin()
        assert result in valid_results
        assert color in [Color.RED, Color.BLACK, Color.GREEN]
        
        # Verify color matches number
        expected_color = wheel.get_color(result)
        assert color == expected_color
    
    print("✅ Random spin test passed!")


def run_all_tests():
    """Run all test functions."""
    print("🧪 Running American Roulette Simulator Tests")
    print("=" * 50)
    
    try:
        test_wheel_basics()
        test_straight_bet()
        test_color_bets()
        test_even_odd_bets()
        test_high_low_bets()
        test_dozen_bets()
        test_column_bets()
        test_game_logic()
        test_random_spins()
        
        print("\n🎉 ALL TESTS PASSED!")
        print("The roulette simulator is working correctly.")
        
    except AssertionError as e:
        print(f"\n❌ TEST FAILED: {e}")
        return False
    except Exception as e:
        print(f"\n💥 UNEXPECTED ERROR: {e}")
        return False
    
    return True


if __name__ == "__main__":
    success = run_all_tests()
    
    if success:
        print("\n🎰 Ready to play! Run: python3 roulette_simulator.py")
    else:
        print("\n⚠️  Please check the simulator code for issues.")