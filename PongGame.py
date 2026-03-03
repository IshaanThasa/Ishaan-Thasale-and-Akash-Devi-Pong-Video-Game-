import turtle
import time
# Setting up the game 
screen = turtle.Screen()
screen.title("Pong")
screen.bgcolor("black")
screen.setup(width=500, height=400)
screen.tracer(0)
# All of the turtules used in the game, the paddle, the ball, and the displays for score, timer, and game over message
paddle = turtle.Turtle()
ball = turtle.Turtle()
score_display = turtle.Turtle()
timer_display = turtle.Turtle()
gameover_display = turtle.Turtle()

# Movement of the Paddle how much it moves left or right when the key is pressed
paddle_direction = 0

def move_left():
    global paddle_direction
    paddle_direction = -0.5

def move_right():
    global paddle_direction
    paddle_direction = 0.5

def stop_paddle():
    global paddle_direction
    paddle_direction = 0


def run_game():
    global paddle_direction

    #  Reset paddle 
    paddle.clear()
    paddle.shape("square")
    paddle.color("white")
    paddle.shapesize(stretch_wid=1, stretch_len=4)
    paddle.penup()
    paddle.goto(0, -160)
    paddle.showturtle()

    #  Reset ball 
    ball.clear()
    ball.shape("circle")
    ball.color("white")
    ball.penup()
    ball.goto(0, 0)
    ball.showturtle()
    ball.dx = 3
    ball.dy = -3
# Resets the game 
    score_display.hideturtle()
    score_display.penup()
    score_display.color("white")
    score_display.goto(-220, 160)

    timer_display.hideturtle()
    timer_display.penup()
    timer_display.color("white")
    timer_display.goto(150, 160)

    gameover_display.hideturtle()
    gameover_display.penup()
    gameover_display.color("white")
    gameover_display.goto(0, 0)
    gameover_display.clear()

    # --- Draw top wall ---
    wall = turtle.Turtle()
    wall.hideturtle()
    wall.penup()
    wall.color("white")
    wall.goto(-250, 185)
    wall.pendown()
    wall.pensize(4)
    wall.goto(250, 185)
    wall.penup()

    #  Game variables 
    score = 0
    start_time = time.time()
    game_running = True
    paddle_direction = 0

    #  Arrow key bindings 
    screen.listen()
    screen.onkeypress(move_left, "Left")
    screen.onkeypress(move_right, "Right")
    screen.onkeyrelease(stop_paddle, "Left")
    screen.onkeyrelease(stop_paddle, "Right")

    # Main part of the actual game 
    while game_running:
        screen.update()

        # Timer
        elapsed = int(time.time() - start_time)
        time_left = 30 - elapsed

        # Update HUD
        score_display.clear()
        score_display.write(f"Score: {score}", font=("Arial", 14, "normal"))
        timer_display.clear()
        timer_display.write(f"Time: {time_left}s", font=("Arial", 14, "normal"))

        # Timer ran out
        if time_left <= 0:
            game_running = False
            break

        # Move paddle with arrow keys
        new_x = paddle.xcor() + (paddle_direction * 15)
        if -210 < new_x < 210:
            paddle.setx(new_x)

        # Move ball
        ball.setx(ball.xcor() + ball.dx)
        ball.sety(ball.ycor() + ball.dy)

        # Bounce off left/right walls
        if ball.xcor() > 235:
            ball.setx(235)
            ball.dx *= -1
        if ball.xcor() < -235:
            ball.setx(-235)
            ball.dx *= -1

        # Bounce off top wall - score a point
        if ball.ycor() > 175:
            ball.sety(175)
            ball.dy *= -1
            score += 1
            ball.dx *= 1.05
            ball.dy *= 1.05

        # Paddle collision
        if (ball.ycor() < -145 and ball.ycor() > -165 and
                paddle.xcor() - 40 < ball.xcor() < paddle.xcor() + 40):
            ball.sety(-145)
            ball.dy *= -1

        # Ball missed paddle
        if ball.ycor() < -195:
            game_running = False
            break

        time.sleep(0.01)

    #  Game Over screen
    ball.hideturtle()
    screen.update()
    gameover_display.write("GAME OVER", align="center", font=("Arial", 24, "bold"))

    restart = turtle.Turtle()
    restart.hideturtle()
    restart.penup()
    restart.color("white")
    restart.goto(0, -30)
    restart.write(f"Final Score: {score}", align="center", font=("Arial", 16, "normal"))

    press_enter = turtle.Turtle()
    press_enter.hideturtle()
    press_enter.penup()
    press_enter.color("white")
    press_enter.goto(0, -60)
    press_enter.write("Press ENTER to restart", align="center", font=("Arial", 12, "normal"))

    screen.update()

    # Bind enter to restart
    screen.onkeypress(run_game, "Return")
    screen.listen()


# --- Start the game ---
run_game()
turtle.done()