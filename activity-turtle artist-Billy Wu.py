# Turtle Artist
# Author: Billy Wu
# Fixed by ChatGPT
# 4 November 2025

import turtle

# --- Setup the window ---
wn = turtle.Screen()
wn.bgcolor("lightcyan")

# --- Create the turtle ---
artist = turtle.Turtle()
artist.speed(0)
artist.pensize(2)
artist.shape("turtle")


# --- Function: Draw a petal ---
def draw_petal(color: str, size: float) -> None:
    """Draws one colorful petal using arcs; size controls radius."""
    artist.color(color)
    artist.begin_fill()
    artist.circle(size, 60)
    artist.left(120)
    artist.circle(size, 60)
    artist.left(120)
    artist.end_fill()


# --- Function: Draw the flower ---
def draw_flower(size: float = 60) -> None:
    """Draws a 6-petal flower with soft colors."""
    colors = [
        "deepskyblue",
        "turquoise",
        "violet",
        "mediumslateblue",
        "lightseagreen",
        "cyan",
    ]
    for color in colors:
        draw_petal(color, size)
        artist.right(60)


# --- Function: Draw a recursive stem ---
def draw_stem(level: int, length: float, pen_width: float) -> None:
    # Ensure we set a valid integer pen width (>= 1)
    safe_width = max(1, int(round(pen_width)))
    artist.pensize(safe_width)

    if level == 0:
        # Draw the short tip and a small flower without stray lines
        artist.color("green")
        artist.forward(length)
        # draw a flower at the tip
        artist.penup()
        saved_heading = artist.heading()
        saved_pos = artist.pos()
        # Slightly move forward so flower sits on tip
        artist.forward(4)
        draw_flower(size=max(10, length * 0.35))
        artist.goto(saved_pos)
        artist.setheading(saved_heading)
        artist.pendown()
        artist.backward(length)
        return

    # Draw main branch
    artist.color("darkgreen")
    artist.forward(length)

    # Left branch
    artist.left(30)
    draw_stem(level - 1, length * 0.75, pen_width * 0.7)
    artist.right(30)

    # Right branch
    artist.right(30)
    draw_stem(level - 1, length * 0.75, pen_width * 0.7)
    artist.left(30)

    # Backtrack
    artist.backward(length)


# --- Main drawing ---
def main() -> None:
    artist.penup()
    artist.goto(0, -250)
    artist.setheading(90)
    artist.pendown()

    # Draw the recursive stem
    draw_stem(4, 80, 6)

    artist.hideturtle()
    wn.exitonclick()


if __name__ == "__main__":
    main()
