import pygame
import random

pygame.init()
pygame.mixer.init(channels=2)
sounds = {"move" : pygame.mixer.Sound(file="music_move.mp3"),
          "game_music" : pygame.mixer.Sound(file="music_music.mp3"),
          "food" : pygame.mixer.Sound(file="unq_gamer_sai_ram.mp3")}

sounds["game_music"].set_volume(0.2)
sounds["move"].set_volume(0.8)
GRID_SIZE = 40
SCREEN_HEIGHT = 800
SCREEN_WIDTH = 800
clock = pygame.time.Clock()

screen = pygame.display.set_mode((SCREEN_HEIGHT,SCREEN_WIDTH),1)
screen.fill("BLACK")
snake_parts_pos = [(400,400),(360,400),(320,400)]

head_pos = "right"
score = 0
snake_food_pos_x = random.randrange(0, SCREEN_WIDTH, GRID_SIZE)
snake_food_pos_y = random.randrange(0, SCREEN_HEIGHT, GRID_SIZE)

snake_food_color = [(255,0,0),(0,255,0),(0,0,255)]


running = True

while running:
    # sounds["game_music"].play()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            sounds["move"].play()
            if event.key == pygame.K_LEFT:
                if head_pos != "right":
                    if (snake_parts_pos[0][0] == snake_food_pos_x) and (snake_parts_pos[0][1] == snake_food_pos_y):
                        sounds["food"].play()
                        score += 1
                        snake_food_pos_x = random.randrange(0, SCREEN_WIDTH, GRID_SIZE)
                        snake_food_pos_y = random.randrange(0, SCREEN_HEIGHT, GRID_SIZE)
                        snake_parts_pos.append((10,10))
                    new_head_x = snake_parts_pos[0][0] -GRID_SIZE
                    new_head_y = snake_parts_pos[0][1] 
                    for i in range(len(snake_parts_pos)-1,0,-1):
                        snake_parts_pos[i] = snake_parts_pos[i-1]
                    snake_parts_pos[0] = (new_head_x, new_head_y)
                    head_pos = "left"
            elif event.key == pygame.K_UP:
                if head_pos != "down":
                    if (snake_parts_pos[0][0] == snake_food_pos_x) and (snake_parts_pos[0][1] == snake_food_pos_y):
                        sounds["food"].play()
                        score += 1
                        snake_food_pos_x = random.randrange(0, SCREEN_WIDTH, GRID_SIZE)
                        snake_food_pos_y = random.randrange(0, SCREEN_HEIGHT, GRID_SIZE)
                        snake_parts_pos.append((10,10))
                    new_head_x = snake_parts_pos[0][0] 
                    new_head_y = snake_parts_pos[0][1] -GRID_SIZE
                    for i in range(len(snake_parts_pos)-1,0,-1):
                        snake_parts_pos[i] = snake_parts_pos[i-1]
                    snake_parts_pos[0] = (new_head_x, new_head_y)
                    head_pos = "up"
            elif event.key == pygame.K_RIGHT:
                if head_pos != "left":
                    if (snake_parts_pos[0][0] == snake_food_pos_x) and (snake_parts_pos[0][1] == snake_food_pos_y):
                        sounds["food"].play()
                        score += 1
                        snake_food_pos_x = random.randrange(0, SCREEN_WIDTH, GRID_SIZE)
                        snake_food_pos_y = random.randrange(0, SCREEN_HEIGHT, GRID_SIZE)
                        snake_parts_pos.append((10,10))
                    new_head_x = snake_parts_pos[0][0] +GRID_SIZE
                    new_head_y = snake_parts_pos[0][1]  
                    for i in range(len(snake_parts_pos)-1,0,-1):
                        snake_parts_pos[i] = snake_parts_pos[i-1]
                    snake_parts_pos[0] = (new_head_x, new_head_y)
                    head_pos = "right"
            elif event.key == pygame.K_DOWN:
                if head_pos != "up":
                    if (snake_parts_pos[0][0] == snake_food_pos_x) and (snake_parts_pos[0][1] == snake_food_pos_y):
                        sounds["food"].play()
                        score += 1
                        snake_food_pos_x = random.randrange(0, SCREEN_WIDTH, GRID_SIZE)
                        snake_food_pos_y = random.randrange(0, SCREEN_HEIGHT, GRID_SIZE)
                        snake_parts_pos.append((10,10))
                    new_head_x = snake_parts_pos[0][0] 
                    new_head_y = snake_parts_pos[0][1] +GRID_SIZE
                    for i in range(len(snake_parts_pos)-1,0,-1):
                        snake_parts_pos[i] = snake_parts_pos[i-1]
                    snake_parts_pos[0] = (new_head_x, new_head_y)
                    head_pos = "down"

    screen.fill("BLACK")

    for part in snake_parts_pos:
        pygame.draw.rect(screen, "GREEN", (part[0], part[1], GRID_SIZE, GRID_SIZE))
    if (snake_food_pos_x and snake_food_pos_y) not in snake_parts_pos:
        pygame.draw.rect(screen, "RED", (snake_food_pos_x, snake_food_pos_y, GRID_SIZE, GRID_SIZE))
        
    pygame.display.flip()
    clock.tick(60)

print(score)
pygame.quit()



