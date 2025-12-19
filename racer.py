"""
Top-View Racer Game
Pure Python turtle implementation of a top-view racing game
Features: circular track, player car control, physics, collision detection, lap timing, and victory system
"""

import turtle
import math
import time

# Game constants
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 800
TRACK_OUTER_RADIUS = 300
TRACK_INNER_RADIUS = 210
TRACK_WIDTH = TRACK_OUTER_RADIUS - TRACK_INNER_RADIUS
START_ANGLE = 90  # degrees (top of circle)
MAX_SPEED = 15.0
ACCELERATION = 0.5
FRICTION = 0.95
TURN_SPEED = 3.0
CRASH_DECELERATION = 0.3  # Speed multiplier when crashing
TOTAL_LAPS = 3

class RacerGame:
    """Main game class for top-view racer"""

    def __init__(self):
        """Initialize the game"""
        # Setup window
        self.screen = turtle.Screen()
        self.screen.setup(WINDOW_WIDTH, WINDOW_HEIGHT)
        self.screen.title("Top-View Racer")
        self.screen.bgcolor("#2d5016")  # Dark green background
        self.screen.tracer(0)  # Turn off automatic updates for smoother animation

        # Game state
        self.speed = 0.0
        self.dx = 0.0
        self.dy = 0.0
        self.current_lap = 0
        self.start_time = 0.0
        self.current_time = 0.0
        self.best_lap = float("inf")
        self.lap_start_time = 0.0
        self.is_racing = False
        self.crashed = False

        # Create UI turtle (hidden)
        self.ui_turtle = turtle.Turtle()
        self.ui_turtle.hideturtle()
        self.ui_turtle.penup()
        self.ui_turtle.color("white")
        self.ui_turtle.goto(-WINDOW_WIDTH//2 + 20, WINDOW_HEIGHT//2 - 40)

        # Draw track
        self.draw_track()

        # Create player car
        self.create_car()

        # Setup keyboard controls
        self.setup_controls()

        # Start game loop
        self.game_loop()

        # Start main loop
        self.screen.mainloop()

    def draw_track(self):
        """Draw the circular race track with start/finish line"""
        track_turtle = turtle.Turtle()
        track_turtle.hideturtle()
        track_turtle.penup()

        # Draw outer track boundary (thick black line)
        track_turtle.goto(0, -TRACK_OUTER_RADIUS)
        track_turtle.pendown()
        track_turtle.pensize(5)
        track_turtle.color("#000000")
        track_turtle.circle(TRACK_OUTER_RADIUS)

        # Draw inner track boundary (thick black line)
        track_turtle.penup()
        track_turtle.goto(0, -TRACK_INNER_RADIUS)
        track_turtle.pendown()
        track_turtle.circle(TRACK_INNER_RADIUS)

        # Draw track area (gray)
        track_turtle.penup()
        track_turtle.goto(0, -TRACK_OUTER_RADIUS)
        track_turtle.pendown()
        track_turtle.color("#4a4a4a")
        track_turtle.begin_fill()
        track_turtle.circle(TRACK_OUTER_RADIUS)
        track_turtle.end_fill()

        # Clear inner circle to create track
        track_turtle.penup()
        track_turtle.goto(0, -TRACK_INNER_RADIUS)
        track_turtle.pendown()
        track_turtle.color("#2d5016")
        track_turtle.begin_fill()
        track_turtle.circle(TRACK_INNER_RADIUS)
        track_turtle.end_fill()

        # Draw start/finish line (white dashed line)
        track_turtle.penup()
        start_x = 0
        start_y = TRACK_INNER_RADIUS
        track_turtle.goto(start_x, start_y)
        track_turtle.setheading(0)  # East
        track_turtle.pendown()
        track_turtle.pensize(4)
        track_turtle.color("#ffffff")

        # Draw dashed line across track
        dash_length = 20
        num_dashes = int(TRACK_WIDTH / dash_length) // 2

        for _ in range(num_dashes):
            track_turtle.forward(dash_length)
            track_turtle.penup()
            track_turtle.forward(dash_length)
            track_turtle.pendown()

    def create_car(self):
        """Create the player's car turtle"""
        # Create custom car shape (triangle)
        car_shape = ((-10, -8), (0, 10), (10, -8), (0, -5))
        self.screen.register_shape("car", car_shape)

        self.car = turtle.Turtle()
        self.car.shape("car")
        self.car.color("#ff0000")  # Red car
        self.car.penup()

        # Place car at starting position
        start_x = 0
        start_y = TRACK_INNER_RADIUS + TRACK_WIDTH / 2
        self.car.goto(start_x, start_y)
        self.car.setheading(START_ANGLE)  # Pointing up (north)

    def setup_controls(self):
        """Setup keyboard bindings for car control"""
        # Movement controls
        self.screen.onkeypress(self.accelerate, "Up")
        self.screen.onkeyrelease(self.stop_acceleration, "Up")
        self.screen.onkeypress(self.decelerate, "Down")
        self.screen.onkeyrelease(self.stop_deceleration, "Down")
        self.screen.onkeypress(self.turn_left, "Left")
        self.screen.onkeyrelease(self.stop_turn_left, "Left")
        self.screen.onkeypress(self.turn_right, "Right")
        self.screen.onkeyrelease(self.stop_turn_right, "Right")

        # Game controls
        self.screen.onkeypress(self.restart, "r")
        self.screen.onkeypress(self.quit, "Escape")

        # Listen for key events
        self.screen.listen()

        # Initialize control state
        self.accelerating = False
        self.decelerating = False
        self.turning_left = False
        self.turning_right = False

    # Control methods
    def accelerate(self):
        """Start accelerating"""
        self.accelerating = True

    def stop_acceleration(self):
        """Stop accelerating"""
        self.accelerating = False

    def decelerate(self):
        """Start decelerating/reversing"""
        self.decelerating = True

    def stop_deceleration(self):
        """Stop decelerating"""
        self.decelerating = False

    def turn_left(self):
        """Start turning left"""
        self.turning_left = True

    def stop_turn_left(self):
        """Stop turning left"""
        self.turning_left = False

    def turn_right(self):
        """Start turning right"""
        self.turning_right = True

    def stop_turn_right(self):
        """Stop turning right"""
        self.turning_right = False

    def restart(self):
        """Restart the game"""
        self.screen.clearscreen()
        RacerGame()

    def quit(self):
        """Quit the game"""
        self.screen.bye()

    def update_car(self):
        """Update car position and physics"""
        # Handle acceleration
        if self.accelerating:
            self.speed += ACCELERATION
            if self.speed > MAX_SPEED:
                self.speed = MAX_SPEED
        elif self.decelerating:
            self.speed -= ACCELERATION
            if self.speed < -MAX_SPEED * 0.5:  # Limited reverse speed
                self.speed = -MAX_SPEED * 0.5
        else:
            # Apply friction when no acceleration
            self.speed *= FRICTION
            # Stop completely when speed is very low
            if abs(self.speed) < 0.1:
                self.speed = 0.0

        # Handle turning
        if self.turning_left:
            self.car.left(TURN_SPEED)
        if self.turning_right:
            self.car.right(TURN_SPEED)

        # Calculate new position based on speed and heading
        heading_rad = math.radians(self.car.heading())
        self.dx = math.cos(heading_rad) * self.speed
        self.dy = math.sin(heading_rad) * self.speed

        # Update position
        new_x = self.car.xcor() + self.dx
        new_y = self.car.ycor() + self.dy
        self.car.goto(new_x, new_y)

    def check_wall_collision(self):
        """Check if car is colliding with track walls"""
        # Calculate distance from center
        distance_from_center = math.hypot(self.car.xcor(), self.car.ycor())

        # Check if outside outer track or inside inner track
        if distance_from_center > TRACK_OUTER_RADIUS or distance_from_center < TRACK_INNER_RADIUS:
            # Crash: decrease speed significantly
            self.speed *= CRASH_DECELERATION

            # Push car back towards track center
            if distance_from_center > TRACK_OUTER_RADIUS:
                # Too far out: push inward
                ratio = TRACK_OUTER_RADIUS / distance_from_center
            else:
                # Too far in: push outward
                ratio = TRACK_INNER_RADIUS / distance_from_center

            new_x = self.car.xcor() * ratio
            new_y = self.car.ycor() * ratio
            self.car.goto(new_x, new_y)

    def check_lap_completion(self):
        """Check if player has completed a lap by crossing the start line"""
        # Only check if moving forward
        if self.speed <= 0:
            return

        # Get current car position and angle
        car_x = self.car.xcor()
        car_y = self.car.ycor()
        car_angle = self.car.heading()

        # Calculate angle from center
        if car_x == 0:
            center_angle = 90 if car_y > 0 else 270
        else:
            center_angle = math.degrees(math.atan2(car_y, car_x))
            # Convert to 0-360 range
            if center_angle < 0:
                center_angle += 360

        # Check if car is near the start line (within 10 degrees of START_ANGLE)
        if abs(center_angle - START_ANGLE) < 10:
            # Check if car is moving in the correct direction (counter-clockwise)
            # For start line at top (90 degrees), counter-clockwise movement means heading should be around 0-180 degrees
            if 0 < car_angle < 180:
                # Complete lap
                self.complete_lap()

    def complete_lap(self):
        """Handle lap completion"""
        if not self.is_racing:
            # Start race timer on first lap crossing
            self.is_racing = True
            self.start_time = self.current_time
            self.lap_start_time = self.current_time

        else:
            # Calculate lap time
            current_lap_time = self.current_time - self.lap_start_time

            # Update best lap
            if current_lap_time < self.best_lap:
                self.best_lap = current_lap_time

            # Increment lap count
            self.current_lap += 1
            self.lap_start_time = self.current_time

            # Check if race is won
            if self.current_lap >= TOTAL_LAPS:
                self.race_won()

    def race_won(self):
        """Handle race victory"""
        self.is_racing = False
        self.speed = 0.0

        # Show victory message
        self.ui_turtle.clear()
        self.ui_turtle.goto(0, 0)
        self.ui_turtle.write("Victory!", align="center", font=("Arial", 48, "bold"))
        self.ui_turtle.goto(0, -60)
        total_time = self.current_time - self.start_time
        self.ui_turtle.write(f"Total Time: {total_time:.1f}s", align="center", font=("Arial", 24, "normal"))
        self.ui_turtle.goto(0, -90)
        self.ui_turtle.write("Press R to restart or ESC to quit", align="center", font=("Arial", 16, "normal"))

    def update_ui(self):
        """Update the UI display"""
        if self.is_racing or self.current_lap == 0:
            self.ui_turtle.clear()

            # Calculate current speed in km/h (simulated)
            speed_kmh = self.speed * 36  # Conversion factor for simulation

            # Display UI elements
            ui_text = f"Speed: {speed_kmh:.0f} km/h\n"
            ui_text += f"Lap: {self.current_lap}/{TOTAL_LAPS}\n"

            if self.is_racing:
                total_time = self.current_time - self.start_time
                ui_text += f"Time: {total_time:.1f}s\n"

                if self.best_lap != float("inf"):
                    ui_text += f"Best Lap: {self.best_lap:.1f}s"

            self.ui_turtle.write(ui_text, align="left", font=("Arial", 14, "normal"))

    def game_loop(self):
        """Main game loop"""
        # Update current time
        self.current_time = time.time()

        # Update car
        self.update_car()

        # Check collisions
        self.check_wall_collision()

        # Check lap completion
        self.check_lap_completion()

        # Update UI
        self.update_ui()

        # Refresh screen
        self.screen.update()

        # Schedule next iteration
        self.screen.ontimer(self.game_loop, 16)  # ~60 FPS

if __name__ == "__main__":
    """Start the game when script is run"""
    try:
        RacerGame()
    except turtle.Terminator:
        # Handle window closure gracefully
        pass