import pygame
from settings import *
from player import Player
from level import Level, LEVELS


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIN_WIDTH, WIN_HEIGHT))
    pygame.display.set_caption("Mario Platformer")
    clock = pygame.time.Clock()

    font = pygame.font.SysFont(FONT_NAME, FONT_SIZE)

    current_level_index = 0
    level = Level(current_level_index)
    player = Player((100, 100))

    score = 0
    camera_x = 0.0
    running = True
    print("Game starting...")

    while running:
        dt = clock.tick(FPS) / 1000

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        keys = pygame.key.get_pressed()
        player.handle_input(keys)
        player.update(dt, level.tiles)

        # ----- coins collection -----
        new_coins = []
        for coin in level.coins:
            if player.rect.colliderect(coin):
                score += 10
            else:
                new_coins.append(coin)
        level.coins = new_coins

        # ----- flag / door to next level -----
        if level.flag and player.rect.colliderect(level.flag):
            if current_level_index < len(LEVELS) - 1:
                current_level_index += 1
                level = Level(current_level_index)
                player.rect.topleft = (100, 100)
                camera_x = 0.0
            else:
                # finished all levels
                print("All levels complete! Final score:", score)
                running = False

        # camera follow
        target_cam_x = player.rect.centerx - WIN_WIDTH // 2
        if target_cam_x < 0:
            target_cam_x = 0
        camera_x += (target_cam_x - camera_x) * CAMERA_LAG
        cam_int = int(camera_x)

        # ----- draw -----
        screen.fill((92, 148, 252))
        level.draw(screen, cam_int)
        player.draw(screen, cam_int)

        # HUD
        hud_text = f"Score: {score}   Level: {current_level_index + 1}/{len(LEVELS)}"
        surf = font.render(hud_text, True, HUD_COLOR)
        screen.blit(surf, (20, 20))

        pygame.display.flip()

    pygame.quit()
    print("Game ended")


if __name__ == "__main__":
    main()
