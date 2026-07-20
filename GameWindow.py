import pygame

class GameWindow:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((1000, 1000))

    def startLoop(self):
        while True:
            pygame.display.flip()
            for e in pygame.event.get():
                if e.type == pygame.QUIT:
                    pygame.quit()
                    exit()
                br = min(pygame.mouse.get_pos()[0], 255)
                self.screen.fill((br, br, br))