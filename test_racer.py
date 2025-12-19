"""
Test script to run the racer game and catch errors
"""

import sys
import traceback

try:
    import racer
    print("Successfully imported racer module")

    # Run the game
    print("Starting game...")
    game = racer.RacerGame()

except Exception as e:
    print(f"Error occurred: {type(e).__name__}: {e}")
    print("Traceback:")
    traceback.print_exc()
    sys.exit(1)