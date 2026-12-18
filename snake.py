# Example file showing a basic pygame "game loop"
import pygame
import keyboard
import random as r

# pygame setup
pygame.init()
screen = pygame.display.set_mode((500, 500))
clock = pygame.time.Clock()
running = True
score = 0
head_pos = (100, 100)
food_pos = (0, 0)
dirrection = ""
worm = [head_pos]
CELL_SIZE = 20

MOVE_EVENT = pygame.USEREVENT + 1
pygame.time.set_timer(MOVE_EVENT, 150)

font = pygame.font.Font(None, 36)

#pos for new food
def new_food(): 
    global food_pos
    food_x = r.randrange(0, screen.get_width() - CELL_SIZE + 1, CELL_SIZE)
    food_y = r.randrange(0, screen.get_height() - CELL_SIZE + 1, CELL_SIZE)
    food_pos = (food_x, food_y)
    print("new food pos: ", food_pos)

def check_collision():
    global food_pos, score
    if head_pos == food_pos:
        score += 1
        print("score updated: ", score)
        new_food()

def step():
    global head_pos, dirrection
    step_size = CELL_SIZE
    if dirrection == "up":
        head_pos = (head_pos[0], head_pos[1] - step_size)
    elif dirrection == "down":
        head_pos = (head_pos[0], head_pos[1] + step_size)
    elif dirrection == "left":
        head_pos = (head_pos[0] - step_size, head_pos[1])
    elif dirrection == "right":
        head_pos = (head_pos[0] + step_size, head_pos[1])

def check_bound(): #works
    global head_pos
    if head_pos[0] < 0 or head_pos[1] < 0:
        pygame.quit() #need a game over state for this 
    elif head_pos[0] > (screen.width - CELL_SIZE) or head_pos[1] > (screen.height - CELL_SIZE):
        pygame.quit()

def check_self():
    return head_pos in worm[:-1]

new_food() #first food pos

while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_w:
                dirrection = "up"
            elif event.key == pygame.K_s:
                dirrection = "down"
            elif event.key == pygame.K_a:
                dirrection = "left"
            elif event.key == pygame.K_d:
                dirrection = "right"
        elif event.type == MOVE_EVENT and dirrection:
            step()
            worm.append(head_pos)
            check_collision()
            if len(worm) > 3 + score:
                worm.pop(0)
            if check_self():
                running = False
            check_bound()

    screen.fill("black")

    for seg in worm:
        pygame.draw.rect(
            screen,
            "green",
            (seg[0], seg[1], CELL_SIZE, CELL_SIZE),
        )

    pygame.draw.rect(
        screen,
        "red",
        (food_pos[0], food_pos[1], CELL_SIZE, CELL_SIZE),
    )
    
    score_text = font.render(f"Score: {score}", True, "white")
    screen.blit(score_text, (10, 10))

    pygame.display.flip()

    clock.tick(60)  # limits FPS to 60

pygame.quit()
