import pygame
import random
pygame.init()

screen_width, screen_height = 800, 500
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Step03. ㅈㅏㅇㅇㅐㅁㅜㄹ ㄷㅡㅇㅈㅏㅇ")

GREEN = (9,69,7)
BG = (255, 250, 219)
RED = (190,0,0)
font = pygame.font.SysFont(None, 36)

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
    dino = Dino()
    obstacles = []
    lives = 10
    hit_cooldown = 0
    running = True
    clock = pygame.time.Clock()

    


    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                dino.jump()

        dino.update()

        if random.randint(1,100) <= 3:
            obstacles.append(Obstacle())
        
        hit_cooldown = max(0, hit_cooldown - 1)

        for obs in obstacles[:]:
            obs.update()
            if obs.rect.x < -40:
                obstacles.remove(obs)
            
            if dino.rect.colliderect(obs.rect) and hit_cooldown == 0:
                lives -= 1
                hit_cooldown = 60
                obstacles.remove(obs)
                if lives <= 0:
                    running = False

        screen.fill(BG)
        pygame.draw.rect(screen, GREEN, dino.rect)
        for obs in obstacles:
            pygame.draw.rect(screen, RED, obs.rect)

        lives_text = font.render(f"Lives: {lives}", True, (255,0,0))
        screen.blit(lives_text, (10,10))

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()

if __name__ == "__main__":
    main()