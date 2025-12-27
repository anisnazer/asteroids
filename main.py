import pygame
import sys
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    print(f"Starting Asteroids with pygame: {pygame.version.vernum}")
    print("Screen width:",SCREEN_WIDTH)
    print("Screen height:",SCREEN_HEIGHT)

    pygame.init()
    time_object = pygame.time.Clock()
    dt = 0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    x = SCREEN_WIDTH / 2
    y = SCREEN_HEIGHT / 2
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    
    Asteroid.containers = (asteroids, updatable, drawable)
    Player.containers = (updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, drawable, updatable)
    
    
    x = SCREEN_WIDTH / 2
    y = SCREEN_HEIGHT / 2
    PP = Player(x, y)
    asteroid_field = AsteroidField()
    while True :
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        updatable.update(dt)
        for obj in drawable:
            obj.draw(screen)
            
        for obj in asteroids:
            if obj.collides_with(PP) :
                log_event("player_hit")
                print("Game Over!")
                sys.exit()
                
        for obj in asteroids:
            for sh in shots:
                if obj.collides_with ( sh ):
                    log_event("asteroid_shot")
                    obj.split()
                    sh.kill()
        
        pygame.display.flip()
        dt = time_object.tick(60) / 1000
        # print(pygame.Vector2(0,1).rotate(90) * 20/1.5)
        # print(dt)


if __name__ == "__main__":
    main()
