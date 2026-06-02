import pgzrun
from random import randint

# Set the screen dimensions
WIDTH = 600
HEIGHT = 600
score = 0
timer=20
game_over = False

# Create actors
fox = Actor("fox")#"image name"
fox.pos = 100, 100
coin = Actor("coin")
coin.pos = 200, 200

def draw():
    screen.fill("green")#screen color
    fox.draw()#show the fox or character
    coin.draw()
    screen.draw.text("Time: " + str(int(timer)), color="black", topright=(WIDTH - 10, 10),fontsize=30)
    screen.draw.text("Score: " + str(score), color="black", topleft=(10, 10),fontsize=30)
    if game_over:
        screen.fill("light blue")
        screen.draw.text("Final Score: "+str(score),center=(300,150),fontsize=60,color="red")
        # fox.draw()
        # coin.draw()

#moves the coin to a random position using rndit which is an inbuilt function
def place_coin():
    coin.x = randint(20, (WIDTH - 40))
    coin.y = randint(20, (HEIGHT - 40))

#to assig true to game ovr when time is up
def time_up():
    global game_over
    game_over=True

#inbuilt pygame zero function. will run every 60 seconds and no need to call. This will help to move fox
def update():
    global score,timer
    if game_over:
        return
    timer-=1/60
    if timer<=0:
        timer=0
        time_up()
    if keyboard.left:
        fox.x=fox.x-5 #moves fox two pixels to left
    elif keyboard.right:
        fox.x=fox.x+5
    elif keyboard.up:
        fox.y = fox.y - 6
    elif keyboard.down:
        fox.y = fox.y + 6

    # Boundary checks to keep the fox inside the screen
    if fox.left < 0:  # If fox goes out of left side
        fox.left = 0
    if fox.right > WIDTH:  # If fox goes out of right side
        fox.right = WIDTH
    if fox.top < 0:  # If fox goes out of the top side
        fox.top = 0
    if fox.bottom > HEIGHT:  # If fox goes out of the bottom side
        fox.bottom = HEIGHT

    coin_collected = fox.colliderect(coin)
    if coin_collected:
        score=score+10
        place_coin()

#will execute time_up() after seven seconds
clock.schedule(time_up,20.0)
# Run the game
pgzrun.go()
