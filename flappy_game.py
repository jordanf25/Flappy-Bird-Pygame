import pygame
from settings import *
import random

def draw_window(window, bird_rect, top_pipe_rect, bottom_pipe_rect):
    window.fill(sky_blue)
    pygame.draw.rect(window, bird_color, bird_rect)
    pygame.draw.rect(window, pipe_color, top_pipe_rect)
    pygame.draw.rect(window, pipe_color, bottom_pipe_rect)
    pygame.display.update()
    
def get_random_height():
    return random.randint(50, 400)

def check_game_over(bird_rect, top_pipe, bottom_pipe):
    if bird_rect.colliderect(top_pipe) or bird_rect.colliderect(bottom_pipe):
        return True
    if bird_rect.top < 0 or bird_rect.bottom > height:
        return True
    return False

def run_game_loop():
    pygame.init()
    window = pygame.display.set_mode((width, height)) 
    pygame.display.set_caption("My Game Template")
    clock = pygame.time.Clock()
    
    bird = pygame.Rect(50, height // 2, 30, 30)
    pipe_x = width
    top_height = get_random_height()
    bird_velocity = 0
    running = True
    while running:
        clock.tick(60) # Lock the speed to 60 FPS
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    bird_velocity = jump_power
        bird_velocity += gravity
        bird.y += bird_velocity
        
        pipe_x -= pipe_speed
        if pipe_x < -50:
            pipe_x = width
            top_height = get_random_height()
        top_pipe = pygame.Rect(pipe_x, 0, 60, top_height)
        bottom_pipe = pygame.Rect(pipe_x, top_height + pipe_gap, 60, height - (top_height + pipe_gap)) 
        if check_game_over(bird, top_pipe, bottom_pipe):
            print("Game Over!")
            pygame.display.update()
            pygame.time.delay(1500)
            running = False
        draw_window(window, bird, top_pipe, bottom_pipe)
    pygame.quit()
  
if __name__ == "__main__":
    run_game_loop()