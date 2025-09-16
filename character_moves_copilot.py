from pico2d import *
import math

open_canvas()

boy = load_image('character.png')

def move_top():
    print('Moving top')
    for x in range(0, 800, 5):
        draw_boy(x, 550)

def move_right():
    print('Moving right')
    for y in range(550, 50, -5):
        draw_boy(800, y)

def move_bottom():
    print('Moving bottom')
    for x in range(800, 0, -5):
        draw_boy(x, 50)

def move_left():
    print('Moving left')
    for y in range(50, 550, 5):
        draw_boy(0, y)

def move_rectangle():
    print("Moving rectangle")
    move_top()
    move_right()
    move_bottom()
    move_left()

def move_triangle_side1():
    print("Moving triangle side 1")
    length = 400  # Increased from 300 to 400
    start_x, start_y = 400, 500  # Top point
    end_x = start_x - length * math.cos(math.radians(60))
    end_y = start_y - length * math.sin(math.radians(60))

    for i in range(50):
        t = i / 50
        x = (1-t) * start_x + t * end_x
        y = (1-t) * start_y + t * end_y
        draw_boy(x, y)

def move_triangle_side2():
    print("Moving triangle side 2")
    length = 400  # Increased from 300 to 400
    start_x = 400 - length * math.cos(math.radians(60))
    start_y = 500 - length * math.sin(math.radians(60))
    end_x = 400 + length * math.cos(math.radians(60))
    end_y = start_y

    for i in range(50):
        t = i / 50
        x = (1-t) * start_x + t * end_x
        y = (1-t) * start_y + t * end_y
        draw_boy(x, y)

def move_triangle_side3():
    print("Moving triangle side 3")
    length = 400  # Increased from 300 to 400
    start_x = 400 + length * math.cos(math.radians(60))
    start_y = 500 - length * math.sin(math.radians(60))
    end_x = 400
    end_y = 500

    for i in range(50):
        t = i / 50
        x = (1-t) * start_x + t * end_x
        y = (1-t) * start_y + t * end_y
        draw_boy(x, y)

def move_triangle():
    print("Moving triangle")
    move_triangle_side1()
    move_triangle_side2()
    move_triangle_side3()

def move_circle():
    print("Moving circle")
    r = 200  # radius
    for deg in range(0, 360, 2):  # Changed from 5 to 2 for smoother movement
        x = r * math.cos(math.radians(deg)) + 400
        y = r * math.sin(math.radians(deg)) + 300
        draw_boy(x, y)
        delay(0.01)  # Added extra delay to slow down circle movement

def draw_boy(x: float, y: float):
    clear_canvas_now()
    boy.draw_now(x, y)
    delay(0.01)

while True:
    move_rectangle()  # Rectangle movement
    move_triangle()   # Triangle movement
    move_circle()     # Circle movement

close_canvas()
