import turtle

# 1. Setup the canvas
screen = turtle.Screen()
screen.title("Coding Country Flags: India 🇮🇳")
screen.setup(width=800, height=600)
screen.bgcolor("#1A1A1A")  # Dark background makes the flag pop

t = turtle.Turtle()
t.speed(4)  # Good speed for a TikTok/Shorts time-lapse
t.pensize(2)

# Flag dimensions
flag_width = 450
band_height = 90
start_x = -225
start_y = 135

def draw_rectangle(x, y, width, height, color):
    """Helper function to draw the colored bands"""
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.color(color)
    t.begin_fill()
    for _ in range(2):
        t.forward(width)
        t.right(90)
        t.forward(height)
        t.right(90)
    t.end_fill()

# ==========================================
# 1. DRAW THE THREE BANDS
# ==========================================
# Top Band: Saffron (Kesari)
draw_rectangle(start_x, start_y, flag_width, band_height, "#FF9933")

# Middle Band: White
draw_rectangle(start_x, start_y - band_height, flag_width, band_height, "#FFFFFF")

# Bottom Band: India Green
draw_rectangle(start_x, start_y - (2 * band_height), flag_width, band_height, "#138808")

# ==========================================
# 2. DRAW THE ASHOKA CHAKRA (Center Wheel)
# ==========================================
# Move to the center of the white band (0, 0)
# Outer blue circle
t.penup()
t.goto(0, -40)  # Radius is 40, so drop down 40 to center it
t.pendown()
t.color("#000080")  # Navy Blue
t.circle(40)

# Inner hub circle
t.penup()
t.goto(0, -5)
t.pendown()
t.circle(5)

# Drawing the 24 Spokes
t.penup()
t.goto(0, 0)  # Go to dead center
t.pendown()

for _ in range(24):
    t.forward(40)      # Draw spoke line out to the edge
    t.backward(40)     # Come back to center
    t.right(15)        # 360 degrees / 24 spokes = 15 degrees change per spoke

# 3. Finish up
t.hideturtle()
screen.exitonclick()
