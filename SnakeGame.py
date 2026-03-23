import pygame
import time
import random
import requests
from io import BytesIO
from PIL import Image


pygame.init()

white = (255, 255, 255)
yellow = (255, 255, 102)
black = (0, 0, 0)
red = (213, 50, 80)
green = (0, 255, 0)
blue = (50, 153, 213)
white = (255,255,255)
head_color = (0,220, 0)


dis_width = 800
dis_height = 600

dis = pygame.display.set_mode((dis_width, dis_height))
pygame.display.set_caption('Snake Game')

clock = pygame.time.Clock()

snake_block = 20
snake_speed = 10

font_style = pygame.font.SysFont(None, 50)
score_font = pygame.font.SysFont(None, 35)

apple_url = "https://www.google.com/url?sa=i&url=https%3A%2F%2Fpixabay.com%2Fillustrations%2Fapple-fruit-food-fresh-healthy-2745220%2F&psig=AOvVaw2AbBqRDgFdoMbNP2LWDzyn&ust=1719391105534000&source=images&cd=vfe&opi=89978449&ved=0CBEQjRxqFwoTCLj1vZSt9oYDFQAAAAAdAAAAABAZ"  # Replace with your image URL
response = requests.get(apple_url)
apple_image = Image.open(BytesIO(response.content))
apple_image = apple_image.resize((snake_block, snake_block))
apple_image = pygame.image.fromstring(apple_image.tobytes(), apple_image.size, apple_image.mode)

def our_snake(snake_block, snake_list):
    for idx, x in enumerate(snake_list):
        color = head_color if idx == len(snake_list) - 1 else green
        pygame.draw.rect(dis, color, [x[0], x[1], snake_block, snake_block])

def message(msg, color, pos):
    mesg = font_style.render(msg, True, color)
    dis.blit(mesg, pos)

def draw_button(msg, color, button_rect, text_rect):
    pygame.draw.rect(dis, color, button_rect)
    message(msg, white, text_rect)
    
def show_score(score):
    value = score_font.render("Your Score: " + str(score), True, white)
    dis.blit(value, [0, 0])

def gameLoop():
    game_over = False
    game_close = False
    game_paused = False

    x1 = dis_width / 2
    y1 = dis_height / 2

    x1_change = 0
    y1_change = 0

    Up=True
    Down=True
    Left=True
    Right=True

    snake_List = []
    Length_of_snake = 1

    foodx = round(random.randrange(0, dis_width - snake_block) / snake_block) * snake_block
    foody = round(random.randrange(0, dis_height - snake_block) / snake_block) * snake_block

    score=0

    while not game_over:

        while game_close:
            dis.fill(black)
            message(f"Your Score: {score}",white,[dis_width/3,dis_height/4.2])
            message("You Lost! Press Q-Quit or P-Play Again", red, [dis_width / 10, dis_height / 2.5])
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        game_over = True
                        game_close = False
                    if event.key == pygame.K_p:
                        gameLoop()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT and Left:
                    Up=True
                    Down=True
                    Right=False
                    x1_change = -snake_block
                    y1_change = 0
                elif event.key == pygame.K_RIGHT and Right:
                    Up=True
                    Down=True
                    Left=False
                    x1_change = snake_block
                    y1_change = 0
                elif event.key == pygame.K_UP and Up:
                    Left=True
                    Right=True
                    Down=False
                    y1_change = -snake_block
                    x1_change = 0
                elif event.key == pygame.K_DOWN and Down:
                    Left=True
                    Right=True
                    Up=False
                    y1_change = snake_block
                    x1_change = 0
                elif event.key == pygame.K_ESCAPE:
                    game_paused = not game_paused

        if game_paused:
            dis.fill(blue)
            message("Paused", yellow, [dis_width / 2 - 70, dis_height / 3])

            restart_button = pygame.Rect(dis_width / 3 - 50, dis_height / 2, 160, 50)
            continue_button = pygame.Rect(2 * dis_width / 3 - 100, dis_height / 2, 170, 50)

            draw_button("Restart", red, restart_button, [restart_button.x + 20, restart_button.y + 10])
            draw_button("Continue", green, continue_button, [continue_button.x + 10, continue_button.y + 10])

            pygame.display.update()

            paused = True
            while paused:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        game_over = True
                        paused = False
                    if event.type == pygame.MOUSEBUTTONDOWN:
                        if restart_button.collidepoint(event.pos):
                            gameLoop()
                        if continue_button.collidepoint(event.pos):
                            game_paused = False
                            paused = False

                clock.tick(15)
            continue

        if x1 >= dis_width or x1 < 0 or y1 >= dis_height or y1 < 0:
            game_close = True
        x1 += x1_change
        y1 += y1_change
        dis.fill(blue)
        dis.blit(apple_image, (foodx, foody))
        snake_Head = []
        snake_Head.append(x1)
        snake_Head.append(y1)
        snake_List.append(snake_Head)
        if len(snake_List) > Length_of_snake:
            del snake_List[0]

        for x in snake_List[:-1]:
            if x == snake_Head:
                game_close = True

        our_snake(snake_block, snake_List)
        show_score(score)

        pygame.display.update()

        if x1 == foodx and y1 == foody:
            foodx = round(random.randrange(0, dis_width - snake_block) / snake_block) * snake_block
            foody = round(random.randrange(0, dis_height - snake_block) / snake_block) * snake_block
            Length_of_snake += 1
            score+=1

        clock.tick(snake_speed)

    pygame.quit()
    quit()

gameLoop()
