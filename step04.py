import pygame
import random
import os
pygame.init()

screen_width, screen_height = 800, 500
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Step04. iwillsingthe67songandyouwillsingalong")

GREEN = (9,69,7)
BG = (255, 250, 219)
RED = (190,0,0)
font = pygame.font.SysFont(None, 36)

pygame.mixer.init()

try:
    jump_sound = pygame.mixer.Sound("sounds/jump.wav")
except pygame.error:
    jump_sound = None

try:
    hit_sound = pygame.mixer.Sound("sounds/crush.wav")
except pygame.error:
    hit_sound = None

try:
    dino_image = pygame.image.load("images/dino.png")
    dino_image = pygame.transform.scale(dino_image, (50,50))
except pygame.error as e:
    dino_image = None

try:
    spike_image = pygame.image.load("images/spike.png")
    spike_image = pygame.transform.scale(spike_image, (40,40))
except pygame.error:
    spike_image = None

def load_high_score():
    if os.path.exists("score.txt"):
        with open("score.txt", "r") as f:
            try:
                return int(f.read().strip())
            except:
                return 0
            
def save_high_score(score):
    with open("score.txt", "w") as f:
        f.write(str(score))

high_score = load_high_score()

class Dino:
    def __init__(self):
        self.rect = pygame.Rect(50,350,50,50)
        self.jumping = False
        self.velocity_y = 0
        self.jump_count = 0
        self.max_jumps = 4
    def jump(self):
        if self.jump_count < self.max_jumps:
            self.jumping = True
            self.velocity_y = -10
            self.jump_count += 1

    def update(self):
        self.rect.y += self.velocity_y
        self.velocity_y += 0.5

        if self.rect.y > 350:
            self.rect.y = 350
            self.jumping = False
            self.velocity_y = 0
            self.jump_count = 0

class Obstacle:
    def __init__(self):
        self.rect = pygame.Rect(800,350,40,40)

    def update(self):
        self.rect.x -= 5
def main():
    global high_score

    clock = pygame.time.Clock()
    start_ticks = pygame.time.get_ticks

    dino = Dino()
    obstacles = []
    lives = 10
    hit_cooldown = 0
    running = True
    clock = pygame.time.Clock()

    


    while running:
        seconds = (pygame.time.get_ticks() - start_ticks) // 1000

        if seconds > high_score:
            high_score = seconds
            save_high_score(high_score)

        font = pygame.font.SysFont(None,36)
        score_text = font.redner(f"Score: {seconds}", True, (0,0,0))
        screen.blit(score_text, (10,10))
        high_score_text = font.render(f"High Score: {high_score}", True, (0,100,200))
        screen.blit(high_score_text, (10,40))
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                dino.jump()

        if random.randint(1,100) <= 3:
            obstacles.append(Obstacle())
        
        hit_cooldown = max(0, hit_cooldown - 1)

        for obs in obstacles[:]:
            obs.update()
            if obs.rect.x < -40:
                obstacles.remove(obs)
            
            if dino.rect.colliderect(obs.rect) and hit_cooldown == 0:
                if hit_sound:
                    hit_sound.play()
                
                lives -= 1
                hit_cooldown = 60
                obstacles.remove(obs)
                if lives <= 0:
                    font = pygame.font.SysFont(None,48)
                    game_over_text = font.render("Game Over", True, (0,0,0))
                    final_score_text = font.render(f"Score: {seconds}", True, (0,0,0))

                    screen.blit(game_over_text, (screen_width // 2 - 100, screen_height // 2))
                    screen.blit(final_score_text, (screen_width // 2 - 120, screen_height // 2 + 30))

                    best_score_text = font.render(f"Best: {high_score}", True, (0,100,200))
                    screen.blit(best_score_text, (screen_width // 2 - 120, screen_height // 2 + 60))

                    running = False

        screen.fill(BG)
        pygame.draw.rect(screen, GREEN, dino.rect)
        for obs in obstacles:
            pygame.draw.rect(screen, RED, obs.rect)

        lives_text = font.render(f"Lives: {lives}", True, (255,0,0))
        screen.blit(lives_text, (10,10))

        dino.update()

        if dino_image:
            screen.blit(dino_image, dino.rect)
        else:
            pygame.draw.rect(screen, GREEN, dino.rect)
        
        for obs in obstacles:
            if spike_image:
                screen.blit(spike_image, obs.rect)
            else:
                pygame.draw.rect(screen, (255,0,0), obs.rect)
        

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()

if __name__ == "__main__":
    main()