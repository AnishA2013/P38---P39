import pygame
import sys
import random

# Initialize
pygame.init()
pygame.mixer.init()

# Window Creation
SCREEN_WIDTH, SCREEN_HEIGHT = 525, 350

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Space Invaders Project")

# FPS
clock = pygame.time.Clock()

# Background image and music (optional)
try:
    background = pygame.image.load("Galaxy Image1.jpg").convert()
except Exception:
    background = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
    background.fill((0, 0, 0))

try:
    pygame.mixer.music.load("background.mp3")
    pygame.mixer.music.play(-1)
except Exception:
    pass

try:
    shoot_sound = pygame.mixer.Sound("shoot.wav")
except Exception:
    shoot_sound = None


class Player(pygame.sprite.Sprite):
    def __init__(self, x, y, image_path=None, width=40, height=20, color=(50, 200, 50)):
        super().__init__()
        self.speed = 5
        if image_path:
            try:
                img = pygame.image.load(image_path).convert_alpha()
                # Optionally scale to a reasonable size
                img = pygame.transform.scale(img, (width, height))
                self.image = img
                self.rect = self.image.get_rect(midbottom=(x, y))
            except Exception:
                # Fallback to simple rectangle if image fails to load
                self.image = pygame.Surface((width, height))
                self.image.fill(color)
                self.rect = self.image.get_rect(midbottom=(x, y))
        else:
            self.image = pygame.Surface((width, height))
            self.image.fill(color)
            self.rect = self.image.get_rect(midbottom=(x, y))

    def update(self, keys_pressed):
        if keys_pressed[pygame.K_LEFT] or keys_pressed[pygame.K_a]:
            self.rect.x -= self.speed
        if keys_pressed[pygame.K_RIGHT] or keys_pressed[pygame.K_d]:
            self.rect.x += self.speed
        # Keep inside screen
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > SCREEN_WIDTH:
            self.rect.right = SCREEN_WIDTH


class Bullet(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((4, 10))
        self.image.fill((255, 255, 255))
        self.rect = self.image.get_rect(center=(x, y))
        self.speed = 8

    def update(self):
        self.rect.y -= self.speed
        if self.rect.bottom < 0:
            self.kill()


class Enemy(pygame.sprite.Sprite):
    def __init__(self, x, y, size=30, color=(200, 50, 50)):
        super().__init__()
        self.image = pygame.Surface((size, size))
        self.image.fill(color)
        self.rect = self.image.get_rect(topleft=(x, y))
        self.speed = random.choice([0, 1, 2])

    def update(self):
        # Simple downward motion; wrap to top if it goes off-screen
        self.rect.y += self.speed
        if self.rect.top > SCREEN_HEIGHT:
            self.rect.y = -random.randint(40, 200)
            self.rect.x = random.randint(0, SCREEN_WIDTH - self.rect.width)


def spawn_enemies(count):
    enemies = pygame.sprite.Group()
    for _ in range(count):
        x = random.randint(0, SCREEN_WIDTH - 30)
        y = random.randint(20, 200)
        enemy = Enemy(x, y)
        enemies.add(enemy)
    return enemies


def main():
    # Sprite groups
    all_sprites = pygame.sprite.Group()
    bullets = pygame.sprite.Group()

    # Create player (one sprite) using Spaceship Image2.png
    player_image_path = "Spaceship Image2.png"
    player = Player(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 10, image_path=player_image_path, width=50, height=40)
    all_sprites.add(player)

    # Create seven enemies at random positions
    enemies = spawn_enemies(7)
    all_sprites.add(enemies)

    # Score variable
    score = 0

    # Font for score display
    font = pygame.font.SysFont(None, 32)

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                bullet = Bullet(player.rect.centerx, player.rect.top)
                bullets.add(bullet)
                all_sprites.add(bullet)
                if shoot_sound is not None:
                    shoot_sound.play()

        keys = pygame.key.get_pressed()
        player.update(keys)

        # Update bullets and enemies
        bullets.update()
        enemies.update()

        # Collision detection: player collides with any enemy
        collided = pygame.sprite.spritecollide(player, enemies, dokill=True)
        if collided:
            score += len(collided)

        # Bullets destroy enemies
        destroyed = pygame.sprite.groupcollide(bullets, enemies, dokilla=True, dokillb=True)
        if destroyed:
            score += len(destroyed)

        # Draw
        screen.blit(background, (0, 0))
        all_sprites.draw(screen)

        # Draw score
        score_surf = font.render(f"Score: {score}", True, (255, 255, 255))
        screen.blit(score_surf, (10, 10))

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
    sys.exit()


if __name__ == '__main__':
    main()
        