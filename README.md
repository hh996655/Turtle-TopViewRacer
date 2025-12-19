# Top-View Racer Game

A simple but complete top-view racing game built entirely with Python's turtle module.

## Features

### Core Gameplay
- **Circular Track**: Two concentric circles with a width of ~90 pixels
- **Player Car**: Custom red arrow-shaped car with smooth movement
- **Physics System**: Realistic acceleration, friction, and turning mechanics
- **Wall Collision**: Crash detection with speed reduction and bounce effect
- **Lap Tracking**: Automatic lap counting (3 laps total) with accurate timing

### Controls
- **↑ (Up Arrow)**: Accelerate
- **↓ (Down Arrow)**: Decelerate/Reverse
- **← (Left Arrow)**: Turn Left
- **→ (Right Arrow)**: Turn Right
- **R**: Restart Game
- **ESC**: Quit Game

### UI Display
- Real-time speed display (km/h)
- Current lap / Total laps
- Elapsed race time
- Best lap time

### Victory System
- Game ends after completing 3 laps
- Victory screen shows total time
- Option to restart or quit

## Technical Implementation

### Pure Turtle Graphics
- All elements drawn using basic turtle commands: circle, line, custom shapes
- No external libraries or image resources used
- Window size: 800x800 pixels

### Game Loop
- ~60 FPS refresh rate using screen.ontimer()
- Smooth animation with screen.tracer(0)
- Keyboard event handling for real-time controls

### Physics
- Acceleration: 0.5 units/frame
- Maximum speed: 15.0 units/frame
- Friction: 0.95 multiplier when not accelerating
- Turn speed: 3.0 degrees/frame
- Crash deceleration: 0.3 multiplier on impact

## How to Run

1. Ensure you have Python 3 installed (turtle is included in standard library)
2. Download the game file: `final_racer.py`
3. Run the game:
   ```bash
   python final_racer.py
   ```
4. Use the arrow keys to control your car
5. Complete 3 laps to win!

## Game Rules

1. Drive your car counter-clockwise around the track
2. Stay between the inner and outer track boundaries
3. Cross the white start line to complete a lap
4. Complete 3 laps in the shortest time possible
5. Try to beat your best lap time!

## Customization

You can easily customize various game parameters by modifying the constants at the top of the file:

- **Track Size**: TRACK_OUTER_RADIUS and TRACK_INNER_RADIUS
- **Speed Limits**: MAX_SPEED and ACCELERATION
- **Turn Sensitivity**: TURN_SPEED
- **Race Length**: TOTAL_LAPS
- **Colors**: Track, car, and background colors

## Troubleshooting

### Game window doesn't open
- Ensure Python is properly installed and in your system PATH
- Try running the game from the command line to see error messages
- Check that your system supports GUI applications

### Controls are unresponsive
- Make sure the game window has focus when playing
- Check that your keyboard is working correctly
- Restart the game if controls become stuck

### Performance issues
- The game is designed to run at ~60 FPS on most systems
- Close other applications if the game runs slowly
- Try reducing the window size (modify WINDOW_WIDTH and WINDOW_HEIGHT)

## License

This game is open source and available for educational purposes. Feel free to modify and share it!

Enjoy racing! 🚗💨