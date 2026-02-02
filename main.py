import pygame

from player import Player

from asteroidfield import AsteroidField
from asteroid import Asteroid

from logger import log_state

from constants import SCREEN_WIDTH, SCREEN_HEIGHT


def main():
    print("Starting Asteroids with pygame version: 2.6.1")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0
 
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
 #   AsteroidField = pygame.sprite.Group()
    
    Asteroid.containers = (asteroids, updatable, drawable)        

    AsteroidField.containers = (updatable,)        

    Player.containers = (updatable, drawable)

    player1 = Player(
        x = SCREEN_WIDTH / 2 - 100,
        y = SCREEN_HEIGHT / 2 - 100
    )

    asteroid_field = AsteroidField()

    while True: 

        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return    

        updatable.update(dt)
         
        screen.fill("black")
        for obj in drawable:
            obj.draw(screen)   
#        player1.draw(screen)
        
        pygame.display.flip()

        dt = clock.tick(60) / 1000
    
if __name__ == "__main__":
    main()
