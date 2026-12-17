import tkinter as tk
import random
import copy

ROW = 25
COL = 25
TILE_SIZE = 25
WINDOW_WIDTH = 25 * COL
WINDOW_HEIGHT = 25 * ROW

class Tile():
    def __init__(self,x, y):
        self.x = x
        self.y = y
        
#creating and editing the window
window = tk.Tk()
window.title("Snake game")
window.resizable(False,False)
canvas = tk.Canvas(window, bg="green", borderwidth=0, height=WINDOW_HEIGHT, width=WINDOW_WIDTH, highlightthickness=0)
canvas.pack()

#window size and opening position
window_height = window.winfo_height()
window_width = window.winfo_width()
screen_height = window.winfo_screenheight()
screen_width = window.winfo_screenwidth()

geo = f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}+{screen_width//2 - WINDOW_WIDTH//2}+{screen_height//2 - WINDOW_HEIGHT//2}"
print(geo)
window.geometry(geo)

snake = Tile(5 * COL, 5 * ROW)
food = Tile(20 * COL, 20 * ROW)
velocityX = 0
velocityY = 0
snake_body = []
score = 0

    
def change_direction(e):
    global velocityX, velocityY, snake

    print(e)
    if e.keysym == "Up" and velocityY != 1:
        velocityX = 0
        velocityY = -1
    elif e.keysym == "Down" and velocityY != -1:
        velocityX = 0
        velocityY = 1
    elif e.keysym == "Left" and velocityX != 1:
        velocityX = -1
        velocityY = 0
    elif e.keysym == "Right" and velocityX != -1:
        velocityX = 1
        velocityY = 0

def colision():
    global snake, food, score
    if snake.x == food.x and snake.y == food.y:
        score += 1
        snake_body.append(Tile(snake.x, snake.y))
        food.x = random.randrange(0, ROW ) * TILE_SIZE
        food.y = random.randrange(0, COL) * TILE_SIZE

def draw_snake_body():
    for body in snake_body:
        canvas.create_rectangle(body.x, body.y, body.x+TILE_SIZE, body.y+TILE_SIZE, fill="light blue")
    
    if len(snake_body) != 0:
        snake_body.pop(0)
        snake_body.append(copy.copy(snake))    

def move():
    global snake

    snake.x += velocityX * TILE_SIZE
    snake.y += velocityY * TILE_SIZE


def draw():
    global velocityX ,velocityY
    
    canvas.delete("all")
    canvas.create_rectangle(food.x, food.y, food.x+TILE_SIZE, food.y+TILE_SIZE, fill="red")     
    canvas.create_rectangle(snake.x, snake.y, snake.x+TILE_SIZE, snake.y+TILE_SIZE, fill="light blue")
    draw_snake_body()

    move()
    colision()


    window.after(100, draw)

draw()


window.bind("<KeyRelease>", change_direction)
window.mainloop()