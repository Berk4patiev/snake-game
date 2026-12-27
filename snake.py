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

    def __str__(self):
        return f"X : {self.x}; Y : {self.y}"

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y
        
#creating and editing the window
window = tk.Tk()
window.title("Snake game")
window.resizable(False,False)
game_canvas = tk.Canvas(window, bg="green", borderwidth=0, height=WINDOW_HEIGHT, width=WINDOW_WIDTH, highlightthickness=0)
game_canvas.pack()

#window size and opening position
window_height = window.winfo_height()
window_width = window.winfo_width()
screen_height = window.winfo_screenheight()
screen_width = window.winfo_screenwidth()

window.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}+{screen_width//2 - WINDOW_WIDTH//2}+{screen_height//2 - WINDOW_HEIGHT//2}")

snake = Tile(3 * COL, 3 * ROW)
food = Tile(5 * COL, 5 * ROW)
velocityX = 0
velocityY = 0
snake_body = []
score = 0 
is_game_over = False

def score_display():
    score_text = game_canvas.create_text(0, 0, text= f"Score: {score}", width=100, anchor="nw", fill="white")

def snake_collision():
    global snake, snake_body

    for body in snake_body[:len(snake_body)-2]:
        if snake == body:
            return True
    return False

def wall_collision():
    if snake.x < 0 or snake.x > WINDOW_WIDTH - 25 or snake.y < 0 or snake.y > WINDOW_HEIGHT - 25:
        return True
    return False

    
    
def change_direction(e):
    global velocityX, velocityY, snake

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

def food_collision():
    global snake, food, score
    if snake == food:
        score += 1
        snake_body.append(Tile(snake.x, snake.y))

    while food in snake_body: 
        food.x = random.randrange(0, ROW ) * TILE_SIZE
        food.y = random.randrange(0, COL) * TILE_SIZE

def draw_snake_body():
    for body in snake_body:
        game_canvas.create_rectangle(body.x, body.y, body.x+TILE_SIZE, body.y+TILE_SIZE, fill="light blue")

def edit_snake_body():
      if len(snake_body) != 0:
        snake_body.pop(0)
        snake_body.append(copy.copy(snake))


def move():
    global snake

    snake.x += velocityX * TILE_SIZE
    snake.y += velocityY * TILE_SIZE


def draw():
    global velocityX ,velocityY, is_game_over

    game_canvas.delete("all")
    game_canvas.create_rectangle(food.x, food.y, food.x+TILE_SIZE, food.y+TILE_SIZE, fill="red")     
    game_canvas.create_rectangle(snake.x, snake.y, snake.x+TILE_SIZE, snake.y+TILE_SIZE, fill="light blue")

    food_collision()
    score_display()
    draw_snake_body()
    if snake_collision():
        is_game_over = True
    edit_snake_body()
    move()
    if wall_collision():
        is_game_over = True

    score_display()
    if is_game_over:
        return

# TODO  add a game end gui which will give the user the option restart the game or close the window
    
    window.after(100, draw)

draw()

window.bind("<KeyRelease>", change_direction)
window.mainloop()
print("after mainloop")