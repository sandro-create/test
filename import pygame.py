import pygame
import sys
import random

# 初始化
pygame.init()

# 視窗設定
WIDTH, HEIGHT = 600, 400
CELL_SIZE = 20
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("貪吃蛇遊戲")

# 顏色設定
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
WHITE = (255, 255, 255)

# 遊戲時鐘
clock = pygame.time.Clock()

# 初始蛇與食物
snake = [(100, 100), (80, 100), (60, 100)]  # 初始三格
direction = "RIGHT"
food = (random.randrange(0, WIDTH, CELL_SIZE), random.randrange(0, HEIGHT, CELL_SIZE))
score = 0

# 字型
font = pygame.font.Font(None, 36)

def draw_snake():
    for x, y in snake:
        pygame.draw.rect(screen, GREEN, (x, y, CELL_SIZE, CELL_SIZE))

def draw_food():
    pygame.draw.rect(screen, RED, (food[0], food[1], CELL_SIZE, CELL_SIZE))

def move_snake():
    global food, score
    x, y = snake[0]
    if direction == "UP":
        y -= CELL_SIZE
    elif direction == "DOWN":
        y += CELL_SIZE
    elif direction == "LEFT":
        x -= CELL_SIZE
    elif direction == "RIGHT":
        x += CELL_SIZE
    new_head = (x, y)

    # 撞牆或撞自己結束
    if (x < 0 or x >= WIDTH or y < 0 or y >= HEIGHT or new_head in snake):
        pygame.quit()
        sys.exit()

    snake.insert(0, new_head)

    # 吃到食物
    if new_head == food:
        score += 1
        food = (random.randrange(0, WIDTH, CELL_SIZE), random.randrange(0, HEIGHT, CELL_SIZE))
    else:
        snake.pop()

def show_score():
    text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(text, (10, 10))

# --- 主遊戲迴圈 ---
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and direction != "DOWN":
                direction = "UP"
            elif event.key == pygame.K_DOWN and direction != "UP":
                direction = "DOWN"
            elif event.key == pygame.K_LEFT and direction != "RIGHT":
                direction = "LEFT"
            elif event.key == pygame.K_RIGHT and direction != "LEFT":
                direction = "RIGHT"

    move_snake()

    # 畫面更新
    screen.fill(BLACK)
    draw_snake()
    draw_food()
    show_score()

    pygame.display.flip()
    clock.tick(5)  # 控制遊戲速度
