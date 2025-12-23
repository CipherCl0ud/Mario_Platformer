import pygame
from settings import GRAVITY, MOVE_SPEED, JUMP_FORCE


class Player:
    def __init__(self, pos):
        # Load Mario sprite from your path
        img_path = r"D:\Project\MarioPlatformer\assets\player\mario.png"
        image = pygame.image.load(img_path).convert_alpha()
        image = pygame.transform.scale(image, (32, 48))

        # Simple animation setup (single frame for now)
        self.frames_idle = [image]
        self.frames_run = [image]
        self.current_frames = self.frames_idle
        self.frame_index = 0
        self.anim_timer = 0.0
        self.anim_speed = 8  # frames per second

        self.image = self.current_frames[self.frame_index]
        self.rect = self.image.get_rect(topleft=pos)

        self.vel = pygame.math.Vector2(0, 0)
        self.on_ground = False

    def handle_input(self, keys):
        self.vel.x = 0
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.vel.x = -MOVE_SPEED
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.vel.x = MOVE_SPEED
        if (keys[pygame.K_SPACE] or keys[pygame.K_UP]) and self.on_ground:
            self.vel.y = JUMP_FORCE
            self.on_ground = False

    def update(self, dt, tiles):
        # Gravity
        self.vel.y += GRAVITY * dt

        # ---- horizontal movement + collisions ----
        self.rect.x += int(self.vel.x * dt)
        for tile in tiles:
            if self.rect.colliderect(tile):
                if self.vel.x > 0:      # moving right
                    self.rect.right = tile.left
                elif self.vel.x < 0:    # moving left
                    self.rect.left = tile.right

        # ---- vertical movement + collisions ----
        self.rect.y += int(self.vel.y * dt)
        self.on_ground = False
        for tile in tiles:
            if self.rect.colliderect(tile):
                if self.vel.y > 0:      # falling
                    self.rect.bottom = tile.top
                    self.vel.y = 0
                    self.on_ground = True
                elif self.vel.y < 0:    # going up
                    self.rect.top = tile.bottom
                    self.vel.y = 0

        # ---- animation state ----
        if self.vel.x == 0:
            self.current_frames = self.frames_idle
        else:
            self.current_frames = self.frames_run

        self.anim_timer += dt * self.anim_speed
        if self.anim_timer >= 1:
            self.anim_timer = 0
            self.frame_index = (self.frame_index + 1) % len(self.current_frames)
            self.image = self.current_frames[self.frame_index]

    def draw(self, surface, cam_x):
        draw_rect = self.rect.copy()
        draw_rect.x -= cam_x
        surface.blit(self.image, draw_rect)
