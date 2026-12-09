import asyncio
import pygame

pygame.init()
screen = pygame.display.set_mode((800, 800))

async def main():
    while True:
        screen.fill((0, 0, 200))
        pygame.display.update()
        await asyncio.sleep(0)

asyncio.run(main())
