import pygame
import requests
import rembg
from io import BytesIO

pygame.init()

#Setting width and height of chess game screen
WIDTH, HEIGHT = 1000,900

screen = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption('Chess Game')

#Initialize fonts and clock
font = pygame.font.Font('Stockport - SS 2 Personal.otf',20)
medium_font = pygame.font.Font('Stockport - SS 2 Personal.otf',40)
big_font = pygame.font.Font('Stockport - SS 2 Personal.otf',50)

timer =pygame.font.time.Clock()
fps = 60


#Game Variable and Images
print(font)
