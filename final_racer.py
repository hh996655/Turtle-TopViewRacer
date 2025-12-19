"""
Top-View Racer Game
Pure Python turtle implementation of a top-view racing game
"""

import turtle
import math
import time

# Game constants
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 800
TRACK_OUTER_RADIUS = 300
TRACK_INNER_RADIUS = 210
MAX_SPEED = 15.0
ACCELERATION = 0.5
FRICTION = 0.95
TURN_SPEED = 3.0
CRASH_DECELERATION = 0.3
TOTAL_LAPS = 3

class RacerGame:
    """Main game class for top-view racer"""

    def __init__(self):
        """Initialize the game"""
        self.screen = turtle.Screen()
        self.screen.setup(WINDOW_WIDTH, WINDOW_HEIGHT)
        self.screen.title("Top-View Racer")
        self.screen.bgcolor("#2d5016")
        self.screen.tracer(0)

        # Game state
        self.speed = 0.0
        self.current_lap = 0
        self.start_time = time.time()
        self.current_time = self.start_time
        self.best_lap = float("inf")
        self.lap_start_time = self.start_time
        self.is_racing = False
        self.has_crossed_start = False  # New flag to track start line crossing

        # UI setup
        self.setup_ui()

        # Draw track
        self.draw_track()

        # Create car
        self.create_car()

        # Setup controls
        self.setup_controls()

        # Start game loop
        self.game_loop()

    def setup_ui(self):
        """Setup UI elements"""
        self.ui_turtle = turtle.Turtle()
        self.ui_turtle.hideturtle()
        self.ui_turtle.penup()
        self.ui_turtle.color("white")
        self.ui_turtle.goto(-380, 350)

    def draw_track(self):
        """Draw the race track"""
        painter = turtle.Turtle()
        painter.hideturtle()
        painter.penup()

        # Outer boundary
        painter.goto(0, -TRACK_OUTER_RADIUS)
        painter.pendown()
        painter.pensize(5)
        painter.color("black")
        painter.circle(TRACK_OUTER_RADIUS)

        # Inner boundary
        painter.penup()
        painter.goto(0, -TRACK_INNER_RADIUS)
        painter.pendown()
        painter.circle(TRACK_INNER_RADIUS)

        # Track area (gray)
        painter.penup()
        painter.goto(0, -TRACK_OUTER_RADIUS)
        painter.pendown()
        painter.color("#4a4a4a")
        painter.begin_fill()
        painter.circle(TRACK_OUTER_RADIUS)
        painter.end_fill()

        # Clear inner area
        painter.penup()
        painter.goto(0, -TRACK_INNER_RADIUS)
        painter.pendown()
        painter.color("#2d5016")
        painter.begin_fill()
        painter.circle(TRACK_INNER_RADIUS)
        painter.end_fill()

        # Start line
        painter.penup()
        painter.goto(0, TRACK_INNER_RADIUS)
        painter.setheading(0)
        painter.pendown()
        painter.pensize(4)
        painter.color("white")

        for _ in range(8):
            painter.forward(15)
            painter.penup()
            painter.forward(15)
            painter.pendown()

    def create_car(self):
        """Create player car"""
        # Create custom car shape
        car_shape = ((-10, -8), (0, 10), (10, -8), (0, -5))
        self.screen.register_shape("car", car_shape)

        self.car = turtle.Turtle()
        self.car.shape("car")
        self.car.color("red")
        self.car.penup()

        # Place at starting position
        start_x = 0
        start_y = (TRACK_INNER_RADIUS + TRACK_OUTER_RADIUS) / 2
        self.car.goto(start_x, start_y)
        self.car.setheading(90)

    def setup_controls(self):
        """Setup keyboard controls"""
        self.accelerating = False
        self.decelerating = False
        self.turning_left = False
        self.turning_right = False

        # Movement keys
        self.screen.onkeypress(self.start_accelerate, "Up")
        self.screen.onkeyrelease(self.stop_accelerate, "Up")
        self.screen.onkeypress(self.start_decelerate, "Down")
        self.screen.onkeyrelease(self.stop_decelerate, "Down")
        self.screen.onkeypress(self.start_turn_left, "Left")
        self.screen.onkeyrelease(self.stop_turn_left, "Left")
        self.screen.onkeypress(self.start_turn_right, "Right")
        self.screen.onkeyrelease(self.stop_turn_right, "Right")

        # Game control keys
        self.screen.onkeypress(self.restart, "r")
        self.screen.onkeypress(self.quit, "Escape")

        self.screen.listen()

    # Control methods
    def start_accelerate(self):
        self.accelerating = True

    def stop_accelerate(self):
        self.accelerating = False

    def start_decelerate(self):
        self.decelerating = True

    def stop_decelerate(self):
        self.decelerating = False

    def start_turn_left(self):
        self.turning_left = True

    def stop_turn_left(self):
        self.turning_left = False

    def start_turn_right(self):
        self.turning_right = True

    def stop_turn_right(self):
        self.turning_right = False

    def restart(self):
        """Restart the game"""
        self.screen.clearscreen()
        self.__init__()

    def quit(self):
        """Quit the game"""
        self.screen.bye()

    def update_car(self):
        """Update car physics and position"""
        # Acceleration
        if self.accelerating:
            self.speed += ACCELERATION
            if self.speed > MAX_SPEED:
                self.speed = MAX_SPEED
        elif self.decelerating:
            self.speed -= ACCELERATION
            if self.speed < -MAX_SPEED * 0.5:
                self.speed = -MAX_SPEED * 0.5
        else:
            self.speed *= FRICTION
            if abs(self.speed) < 0.1:
                self.speed = 0.0

        # Turning
        if self.turning_left:
            self.car.left(TURN_SPEED)
        if self.turning_right:
            self.car.right(TURN_SPEED)

        # Move car
        heading_rad = math.radians(self.car.heading())
        dx = math.cos(heading_rad) * self.speed
        dy = math.sin(heading_rad) * self.speed
        self.car.goto(self.car.xcor() + dx, self.car.ycor() + dy)

    def check_collision(self):
        """Check for wall collisions"""
        distance = math.hypot(self.car.xcor(), self.car.ycor())
        if distance > TRACK_OUTER_RADIUS or distance < TRACK_INNER_RADIUS:
            self.speed *= CRASH_DECELERATION
            # Push car back to track
            if distance > TRACK_OUTER_RADIUS:
                ratio = TRACK_OUTER_RADIUS / distance
            else:
                ratio = TRACK_INNER_RADIUS / distance
            self.car.goto(self.car.xcor() * ratio, self.car.ycor() * ratio)

    def check_lap(self):
        """Check if lap is completed"""
        if self.speed <= 0:
            return

        car_x = self.car.xcor()
        car_y = self.car.ycor()

        # Calculate angle from center
        if car_x == 0:
            angle = 90 if car_y > 0 else 270
        else:
            angle = math.degrees(math.atan2(car_y, car_x))
            if angle < 0:
                angle += 360

        # Check if near start line (within 10 degrees)
        if abs(angle - 90) < 10:
            # Check moving direction (counter-clockwise)
            if 0 < self.car.heading() < 180:
                # New logic to prevent initial position false detection
                # Only count lap if we've moved away from start first
                if self.is_racing:
                    # Already racing - count this as valid lap completion
                    self.complete_lap()
                else:
                    # Not yet racing - mark that we've crossed start line
                    # This prevents counting the initial position as a lap
                    # Only start racing when we've moved away from start
                    # Check if we've moved a significant distance from initial position
                    distance_from_start = math.hypot(car_x - 0, car_y - ((TRACK_INNER_RADIUS + TRACK_OUTER_RADIUS) / 2))
                    if distance_from_start > 50:  # Require significant movement before starting race
                        self.complete_lap()

    def complete_lap(self):
        """Handle lap completion"""
        if not self.is_racing:
            self.is_racing = True
            self.start_time = time.time()
            self.lap_start_time = self.start_time

        else:
            lap_time = time.time() - self.lap_start_time
            if lap_time < self.best_lap:
                self.best_lap = lap_time

            self.current_lap += 1
            self.lap_start_time = time.time()

            if self.current_lap >= TOTAL_LAPS:
                self.show_victory()

    def show_victory(self):
        """Show victory screen"""
        self.is_racing = False
        self.speed = 0.0

        self.ui_turtle.clear()
        self.ui_turtle.goto(0, 0)
        self.ui_turtle.write("Victory!", align="center", font=("Arial", 48, "bold"))
        self.ui_turtle.goto(0, -60)
        total_time = time.time() - self.start_time
        self.ui_turtle.write(f"Total Time: {total_time:.1f}s", align="center", font=("Arial", 24, "normal"))
        self.ui_turtle.goto(0, -90)
        self.ui_turtle.write("Press R to restart or ESC to quit", align="center", font=("Arial", 16, "normal"))

    def update_ui(self):
        """Update UI display"""
        # Always update UI regardless of game state
        self.ui_turtle.clear()
        self.ui_turtle.color("white")

        # Calculate UI values
        speed_kmh = self.speed * 36
        lap_info = f"Lap: {self.current_lap}/{TOTAL_LAPS}"

        # Build UI text with line breaks, ensuring it fits on screen
        ui_text = []
        ui_text.append(f"Speed: {speed_kmh:.0f} km/h")
        ui_text.append(lap_info)

        if self.is_racing:
            total_time = time.time() - self.start_time
            ui_text.append(f"Time: {total_time:.1f}s")
            if self.best_lap != float("inf"):
                ui_text.append(f"Best Lap: {self.best_lap:.1f}s")

        # Join text with newlines
        ui_text_str = "\n".join(ui_text)

        # Position UI at top-left corner, within screen bounds
        # Use safe margins from edge (20 pixels)
        self.ui_turtle.goto(-WINDOW_WIDTH//2 + 20, WINDOW_HEIGHT//2 - 20)

        # Write UI text with smaller font to ensure it fits
        self.ui_turtle.write(ui_text_str, align="left", font=("Arial", 12, "normal"))

    def game_loop(self):
        """Main game loop"""
        # Update car
        self.update_car()

        # Check collision
        self.check_collision()

        # Check lap
        self.check_lap()

        # Update UI
        self.update_ui()

        # Refresh screen
        self.screen.update()

        # Schedule next frame
        self.screen.ontimer(self.game_loop, 16)

if __name__ == "__main__":
    print("Starting Top-View Racer Game...")
    print("Controls:")
    print("- Arrow Up: Accelerate")
    print("- Arrow Down: Decelerate/Reverse")
    print("- Arrow Left: Turn Left")
    print("- Arrow Right: Turn Right")
    print("- R: Restart Game")
    print("- ESC: Quit Game")
    print()

    try:
        game = RacerGame()
        turtle.mainloop()
    except KeyboardInterrupt:
        print("\nGame exited by user")
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()