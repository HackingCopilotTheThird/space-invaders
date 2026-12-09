import asyncio
import random
import sys
import traceback
import pygame

pygame.init()

screen_width = 750
screen_height = 700
offset = 50

grey = (29, 29, 27)
yellow = (243, 216, 63)

screen = pygame.display.set_mode((screen_width + offset, screen_height + 2 * offset))
clock = pygame.time.Clock()


def progress(step, bg=(0, 0, 200)):
    screen.fill(bg)
    for i in range(step):
        pygame.draw.rect(screen, (0, 220, 0), (30 + i * 70, 30, 50, 50))
    pygame.display.update()


def show_error(step, text):
    progress(step, (150, 0, 0))
    try:
        f = pygame.font.Font("monogram.ttf", 26)
        lines = [text[i:i + 50] for i in range(0, len(text), 50)]
        for n, line in enumerate(lines[:20]):
            screen.blit(f.render(line, False, (255, 255, 255)), (30, 110 + n * 30))
        pygame.display.update()
    except Exception:
        pass


async def main():
    step = 1
    progress(step)  # blue + 1 square = window works
    await asyncio.sleep(0.5)

    try:
        step = 2
        progress(step)
        await asyncio.sleep(0.5)
        font = pygame.font.Font("monogram.ttf", 40)
        level_surface = font.render("LEVEL 01", False, yellow)
        game_over_surface = font.render("GAME OVER", False, yellow)
        score_text_surface = font.render("SCORE", False, yellow)
        highscore_text_surface = font.render("HIGH-SCORE", False, yellow)

        step = 3
        progress(step)
        await asyncio.sleep(0.5)
        from game import Game

        step = 4
        progress(step)
        await asyncio.sleep(0.5)
        game = Game(screen_width, screen_height, offset)

        shoot_laser = pygame.USEREVENT
        pygame.time.set_timer(shoot_laser, 300)
        mysteryship = pygame.USEREVENT + 1
        pygame.time.set_timer(mysteryship, random.randint(4000, 8000))

        step = 5
        progress(step)
        await asyncio.sleep(0.5)
    except Exception as e:
        traceback.print_exc()
        show_error(step, type(e).__name__ + ": " + str(e))
        while True:
            await asyncio.sleep(1)

    error_text = None
    while True:
        if error_text is not None:
            show_error(6, "LOOP: " + error_text)
            await asyncio.sleep(0.5)
            continue
        try:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == shoot_laser and game.run:
                    game.alien_shoot_laser()
                if event.type == mysteryship and game.run:
                    game.create_mystery_ship()
                    pygame.time.set_timer(mysteryship, random.randint(4000, 8000))

            keys = pygame.key.get_pressed()
            if keys[pygame.K_SPACE] and game.run == False:
                game.reset()

            if game.run:
                game.spaceship_group.update()
                game.move_aliens()
                game.alien_lasers_group.update()
                game.mystery_ship_group.update()
                game.check_for_collisions()

            screen.fill(grey)
            pygame.draw.rect(screen, yellow, (10, 10, 780, 780), 2, 0, 60, 60, 60, 60)
            pygame.draw.line(screen, yellow, (25, 730), (775, 730), 3)

            if game.run:
                screen.blit(level_surface, (570, 740, 50, 50))
            else:
                screen.blit(game_over_surface, (570, 740, 50, 50))

            x = 50
            for life in range(game.lives):
                screen.blit(game.spaceship_group.sprite.image, (x, 745))
                x += 50

            screen.blit(score_text_surface, (50, 15, 50, 50))
            screen.blit(font.render(str(game.score).zfill(5), False, yellow), (50, 40, 50, 50))
            screen.blit(highscore_text_surface, (550, 15, 50, 50))
            screen.blit(font.render(str(game.highscore).zfill(5), False, yellow), (625, 40, 50, 50))

            game.spaceship_group.draw(screen)
            game.spaceship_group.sprite.lasers_group.draw(screen)
            for obstacle in game.obstacles:
                obstacle.blocks_group.draw(screen)
            game.aliens_group.draw(screen)
            game.alien_lasers_group.draw(screen)
            game.mystery_ship_group.draw(screen)

            pygame.display.update()
        except Exception as e:
            traceback.print_exc()
            error_text = type(e).__name__ + ": " + str(e)

        clock.tick(60)
        await asyncio.sleep(0)


asyncio.run(main())