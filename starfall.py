import pygame

pygame.init()

WIDTH = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Starfall")
clock = pygame.time.Clock()


class Player:
    def __init__(self):
        self.width = 40
        self.height = 40
        self.x = WIDTH // 2 - self.width // 2   # start centered
        self.y = HEIGHT - 80                      # near the bottom
        self.speed = 6

    def move(self, keys):
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.x = self.x - self.speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.x = self.x + self.speed
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            self.y = self.y - self.speed
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            self.y = self.y + self.speed

        # keep the ship on screen
        if self.x < 0:
            self.x = 0
        if self.x > WIDTH - self.width:
            self.x = WIDTH - self.width
        if self.y < 0:
            self.y = 0
        if self.y > HEIGHT - self.height:
            self.y = HEIGHT - self.height

    def draw(self):
        pygame.draw.rect(screen, (0, 200, 255),
                         (self.x, self.y, self.width, self.height))
    def rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)
        

class Bullet:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.width = 6
        self.height = 14
        self.speed = 10

    def move(self):
        self.y = self.y - self.speed   # bullets travel UP (y decreases)

    def draw(self):
        pygame.draw.rect(screen, (255, 255, 100),
                         (self.x, self.y, self.width, self.height))

    def off_screen(self):
        return self.y < 0   # True once it leaves the top
    def rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)

import random   # add this at the very top with the other imports


class Enemy:
    def __init__(self):
        self.width = 40
        self.height = 40
        self.x = random.randint(0, WIDTH - self.width)   # random across the top
        self.y = -self.height                             # start just above screen
        self.speed = random.randint(2, 5)

    def move(self):
        self.y = self.y + self.speed   # fall DOWN

    def draw(self):
        pygame.draw.rect(screen, (255, 80, 80),
                         (self.x, self.y, self.width, self.height))

    def off_screen(self):
        return self.y > HEIGHT   # went past the bottom
    def rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)

player = Player()
bullets = []
fire_cooldown = 0
enemies = []
spawn_timer = 0
lives = 3
score = 0
font = pygame.font.SysFont("consolas", 28)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()   # which keys are held down right now
    player.move(keys)
    # firing
    if fire_cooldown > 0:
        fire_cooldown = fire_cooldown - 1
    if keys[pygame.K_SPACE] and fire_cooldown == 0:
        bullet_x = player.x + player.width // 2 - 3   # center of ship
        bullets.append(Bullet(bullet_x, player.y))
        fire_cooldown = 12                             # frames until next shot

    # update bullets
    for bullet in bullets:
        bullet.move()
    bullets = [b for b in bullets if not b.off_screen()]   # drop off-screen ones

    screen.fill((10, 10, 30))         # dark space-blue background
    # spawn enemies
    spawn_timer = spawn_timer + 1
    if spawn_timer >= 40:              # every 40 frames (~0.65s)
        enemies.append(Enemy())
        spawn_timer = 0

    # update enemies
    for enemy in enemies:
        enemy.move()
    enemies = [e for e in enemies if not e.off_screen()]

    # bullet-enemy collisions
    for bullet in bullets[:]:               # [:] = loop over a copy so we can remove safely
        for enemy in enemies[:]:
            if bullet.rect().colliderect(enemy.rect()):
                if bullet in bullets:
                    bullets.remove(bullet)
                if enemy in enemies:
                    enemies.remove(enemy)
                    score = score + 10 
                break                        # this bullet is gone, stop checking it

    # player-enemy collisions
    for enemy in enemies[:]:
        if player.rect().colliderect(enemy.rect()):
            enemies.remove(enemy)
            lives = lives - 1

    player.draw()
    for bullet in bullets:
        bullet.draw()
    for enemy in enemies:
        enemy.draw()
        # HUD
    score_text = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(score_text, (10, 10))

    lives_text = font.render(f"Lives: {lives}", True, (255, 255, 255))
    screen.blit(lives_text, (WIDTH - 140, 10))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()