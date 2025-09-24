import pygame
import random
import os


pygame.init()
pygame.mixer.init()


WHITE = (255, 255, 255)
RED   = (255, 0, 0)
BLACK = (0, 0, 0)
BLUE  = (0, 0, 255)
GREEN = (0, 255, 0)

# Gamewindow
SCREEN_W, SCREEN_H = 1000, 700
gameWindow = pygame.display.set_mode((SCREEN_W, SCREEN_H))
pygame.display.set_caption("ROOSH AND SNAKES")


clock = pygame.time.Clock()
BASE_FONT = pygame.font.SysFont(None, 40)
BIG_FONT  = pygame.font.SysFont(None, 72)

#Sounds
EAT_FN = "BEEP.wav"
GAMEOVER_FN = "GAMEOVER.wav"
BGM_FN = "BACKGROUND MUSIC.wav"

eat_sound = pygame.mixer.Sound(EAT_FN)
gameover_sound = pygame.mixer.Sound(GAMEOVER_FN)

# Start background music
if os.path.exists(BGM_FN):
    pygame.mixer.music.load(BGM_FN)
    pygame.mixer.music.play(-1)  # loop indefinitely
    pygame.mixer.music.set_volume(0.3)
else:
    print(f"Background music file '{BGM_FN}' not found!")

#Highschore 
HS_FILE = "highscore.txt"
if not os.path.exists(HS_FILE):
    with open(HS_FILE, "w") as f:
        f.write("0")

def read_highscore():
    try:
        with open(HS_FILE, "r") as f:
            return int(f.read().strip() or 0)
    except:
        return 0

def write_highscore(hs):
    try:
        with open(HS_FILE, "w") as f:
            f.write(str(hs))
    except Exception as e:
        print("Could not write highscore:", e)

# Game functions
def draw_text(text, font, color, x, y):
    surf = font.render(str(text), True, color)
    gameWindow.blit(surf, (x, y))

def plot_snake(snake_list, size, color=BLACK):
    for seg in snake_list:
        pygame.draw.rect(gameWindow, color, [int(seg[0]), int(seg[1]), size, size])

#Creating the loop
def gameloop():
    highscore = read_highscore()

    exit_game = False
    game_over = False
    played_gameover_sound = False

    
    snake_x = 45.0
    snake_y = 55.0
    velocity_x = 0.0
    velocity_y = 0.0
    init_velocity = 3.0
    snake_size = 15
    fps = 60

    score = 0
    snk_list = []
    snk_length = 1

   
    food_x = random.randint(20, SCREEN_W - snake_size - 20)
    food_y = random.randint(20, SCREEN_H - snake_size - 20)

    # music is playing when the game restarts
    if not pygame.mixer.music.get_busy() and os.path.exists(BGM_FN):
        pygame.mixer.music.play(-1)

    while not exit_game:
        if game_over:
            gameWindow.fill(WHITE)
            draw_text("Oops! Game is Over!", BIG_FONT, GREEN, SCREEN_W//2 - 200, SCREEN_H//2 - 50)
            draw_text(f"Final Score: {score}", BASE_FONT, RED, SCREEN_W//2 - 80, SCREEN_H//2 + 20)
            draw_text("Press Enter to Play Again", BASE_FONT, BLACK, SCREEN_W//2 - 150, SCREEN_H//2 + 60)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    exit_game = True
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:
                        gameloop()  

            if not played_gameover_sound:
                gameover_sound.play()
                played_gameover_sound = True

        else:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    exit_game = True
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RIGHT:
                        velocity_x = init_velocity
                        velocity_y = 0
                    elif event.key == pygame.K_LEFT:
                        velocity_x = -init_velocity
                        velocity_y = 0
                    elif event.key == pygame.K_UP:
                        velocity_y = -init_velocity
                        velocity_x = 0
                    elif event.key == pygame.K_DOWN:
                        velocity_y = init_velocity
                        velocity_x = 0

            snake_x += velocity_x
            snake_y += velocity_y

            # Eating food
            if abs(snake_x - food_x) < snake_size and abs(snake_y - food_y) < snake_size:
                score += 10
                eat_sound.play()
                food_x = random.randint(20, SCREEN_W - snake_size - 20)
                food_y = random.randint(20, SCREEN_H - snake_size - 20)
                snk_length += 5
                init_velocity += 0.2  # gradually increase speed

            # Draw background
            gameWindow.fill(WHITE)

            # Draw food and score
            pygame.draw.rect(gameWindow, BLUE, [food_x, food_y, snake_size, snake_size])
            draw_text(f"Score: {score}   High Score: {highscore}", BASE_FONT, RED, 5, 5)

            # Snake body
            head = [snake_x, snake_y]
            snk_list.append(head)
            if len(snk_list) > snk_length:
                del snk_list[0]

            # Collision with self
            if head in snk_list[:-1]:
                game_over = True
                if score > highscore:
                    highscore = score
                    write_highscore(highscore)

            # Collision with walls
            if snake_x < 0 or snake_x > SCREEN_W or snake_y < 0 or snake_y > SCREEN_H:
                game_over = True
                if score > highscore:
                    highscore = score
                    write_highscore(highscore)

            plot_snake(snk_list, snake_size, BLACK)

        pygame.display.update()
        clock.tick(fps)

    pygame.quit()
    quit()

gameloop()
