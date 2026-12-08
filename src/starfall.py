import pygame # pyright: ignore[reportMissingImports]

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

class Particle:
    def __init__(self, x, y, color):
        self.x = x
        self.y = y
        self.color = color
        self.size = random.randint(3, 7)
        self.vx = random.uniform(-3, 3)    # random horizontal speed
        self.vy = random.uniform(-3, 3)    # random vertical speed
        self.life = 30                      # frames until it disappears

    def update(self):
        self.x = self.x + self.vx
        self.y = self.y + self.vy
        self.life = self.life - 1

    def draw(self):
        pygame.draw.rect(screen, self.color,
                         (int(self.x), int(self.y), self.size, self.size))

    def dead(self):
        return self.life <= 0

player = Player()
bullets = []
fire_cooldown = 0
enemies = []
spawn_timer = 0
lives = 3
score = 0
font = pygame.font.SysFont("consolas", 28)
particles = []
shake = 0
game_over = False
started = False

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r and game_over:
                player = Player()
                bullets = []
                enemies = []
                particles = []
                lives = 3
                score = 0
                spawn_timer = 0
                game_over = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and not started:
                started = True


    if not game_over:
        keys = pygame.key.get_pressed()
        player.move(keys)

        # firing
        if fire_cooldown > 0:
            fire_cooldown = fire_cooldown - 1
        if keys[pygame.K_SPACE] and fire_cooldown == 0:
            bullet_x = player.x + player.width // 2 - 3
            bullets.append(Bullet(bullet_x, player.y))
            fire_cooldown = 12

        # update bullets
        for bullet in bullets:
            bullet.move()
        bullets = [b for b in bullets if not b.off_screen()]

        # spawn enemies
        spawn_timer = spawn_timer + 1
        spawn_rate = max(15, 40 - score // 100)   # faster as score climbs, floor of 15
        if spawn_timer >= spawn_rate:
            enemies.append(Enemy())
            spawn_timer = 0

        # update enemies
        for enemy in enemies:
            enemy.move()
        enemies = [e for e in enemies if not e.off_screen()]

        # bullet-enemy collisions
        for bullet in bullets[:]:
            for enemy in enemies[:]:
                if bullet.rect().colliderect(enemy.rect()):
                    if bullet in bullets:
                        bullets.remove(bullet)
                    if enemy in enemies:
                        enemies.remove(enemy)
                        score = score + 10
                        for i in range(15):
                            particles.append(Particle(enemy.x + enemy.width // 2,
                                                      enemy.y + enemy.height // 2,
                                                      (255, 150, 50)))
                    break

        # player-enemy collisions
        for enemy in enemies[:]:
            if player.rect().colliderect(enemy.rect()):
                enemies.remove(enemy)
                lives = lives - 1
                shake = 12                
                if lives <= 0:
                    game_over = True

        # update particles
        for particle in particles:
            particle.update()
        particles = [p for p in particles if not p.dead()]

    # ---- drawing ----
    if shake > 0:
        screen.fill((40, 10, 10))
        shake = shake - 1
    else:
        screen.fill((10, 10, 30))

    if not started:
        title = font.render("STARFALL", True, (0, 200, 255))
        screen.blit(title, (WIDTH // 2 - 70, HEIGHT // 2 - 40))
        prompt = font.render("Press SPACE to start", True, (255, 255, 255))
        screen.blit(prompt, (WIDTH // 2 - 140, HEIGHT // 2 + 20))
    elif not game_over:
        player.draw()
        for bullet in bullets:
            bullet.draw()
        for enemy in enemies:
            enemy.draw()
        for particle in particles:
            particle.draw()

        score_text = font.render(f"Score: {score}", True, (255, 255, 255))
        screen.blit(score_text, (10, 10))
        lives_text = font.render(f"Lives: {lives}", True, (255, 255, 255))
        screen.blit(lives_text, (WIDTH - 140, 10))
    else:
        over_text = font.render("GAME OVER", True, (255, 80, 80))
        screen.blit(over_text, (WIDTH // 2 - 80, HEIGHT // 2 - 60))
        final_text = font.render(f"Final Score: {score}", True, (255, 255, 255))
        screen.blit(final_text, (WIDTH // 2 - 110, HEIGHT // 2 - 10))
        restart_text = font.render("Press R to restart", True, (200, 200, 200))
        screen.blit(restart_text, (WIDTH // 2 - 130, HEIGHT // 2 + 40))
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
