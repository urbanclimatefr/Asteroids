import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT 
from logger import log_state
def main():
    print("Starting Asteroids!")
    print("Screen width: {}".format(SCREEN_WIDTH))
    print("Screen height: {}".format(SCREEN_HEIGHT))

    # Initialize Pygame
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()

    # Main game loop
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        # Update game state
        log_state()

        # Clear screen
        screen.fill("black")

        # Refresh display
        pygame.display.flip()

if __name__ == "__main__":
    main()
