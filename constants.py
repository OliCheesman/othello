import pygame

pygame.init()

WIDTH, HEIGHT = 600, 400
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREY = (192, 192, 192) 
GREEN = (0, 128, 0)
RED = (255, 0, 0)
DARK_GREY = (160, 160, 160)
BUTTON = (120, 120, 120)
FONT = "Oswald-VariableFont_wght.ttf"
ALLOWED_CHARACTERS = "1234567890-_=+!£$%^&*()_qwertyuiopasdfghjklzxcvbnmQWERTYUIOPASDFGHJKLZXCVBNM,./<>?[]#{}~;':@"
smallFont = pygame.font.Font(FONT, 20)
mediumFont = pygame.font.Font(FONT, 28)
largeFont = pygame.font.Font(FONT, 40)
massiveFont = pygame.font.Font(FONT, 100)