import pygame

from logger import log_state

from constants import SCREEN_WIDTH, SCREEN_HEIGHT


def main():
    print("Starting Asteroids with pygame version: 2.6.1")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT-300}")

    pygame.init()

    log_state()
    
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT-300))

    while True: 
        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return    
        
        screen.fill("black")
        pygame.display.flip()

        
    
if __name__ == "__main__":
    main()
