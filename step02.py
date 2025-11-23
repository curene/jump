import pygame
pygame.init()

screen_width, screen_height = 800, 500
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Step02. 점프 기능")

GREEN = (9,69,7)
BG = (255, 250, 219)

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

def main():
    dino = Dino()
    running = True
    clock = pygame.time.Clock()

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                dino.jump()

        dino.update()

        screen.fill(BG)
        pygame.draw.rect(screen, GREEN, dino.rect)
        pygame.display.flip()
        clock.tick(60)

    pygame.quit()

if __name__ == "__main__":
    main()