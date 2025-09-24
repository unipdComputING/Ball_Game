import pygame
import random
import math
from ball import Ball
from laser import Laser
from score import Score
from boundary import check_boundaries, check_laser_life
from contact import contact_controls

def draw() -> None:
   pygame.init()
   screen = pygame.display.set_mode((800, 800))
   clock = pygame.time.Clock()

   score = Score(0, 0, 800, 50)

   running = True
   clicked: bool = False
   LASER_VELOCITY: float = 15.0

   balls: list[Ball] = [Ball(random.uniform(100., 700.), 100.),
                        Ball(random.uniform(100., 700.),   0.)
                        ]
   
   # lasers: list[Laser] = [Laser(400.0, 800.0)]
   # lasers[0].set_velocity(vy = -LASER_VELOCITY)
   lasers: list[Laser] = []
   
   increment: int = 0
   max_increment: int = 100



   while running:
      screen.fill((255,255,255))
      # poll for events
      # pygame.QUIT event means the user clicked X to close your window
      for event in pygame.event.get():
         if event.type == pygame.QUIT:
            running = False
         elif event.type == pygame.MOUSEWHEEL:
            zoom += event.y * 0.1
         elif event.type == pygame.MOUSEBUTTONDOWN or event.type == pygame.KEYDOWN:
            clicked = True
            if pygame.mouse.get_pressed()[0] or event.key == pygame.K_RETURN:
                  x, y = pygame.mouse.get_pos()
                  new_laser = Laser(400.0, 800.0)
                  dx: float = x - 400.0
                  dy: float = y - 800.0
                  dist: float = math.sqrt(dx * dx + dy * dy)
                  if dist != 0.0:
                    nx: float = dx / dist
                    ny: float = dy / dist
                    new_laser.set_velocity(LASER_VELOCITY * nx, LASER_VELOCITY * ny)
                    lasers.append(new_laser)

            elif pygame.mouse.get_pressed()[1]:
                  dx, dy = pygame.mouse.get_rel()
         elif event.type == pygame.MOUSEBUTTONUP:
            clicked = False
         elif event.type == pygame.MOUSEMOTION:
            if clicked:
               if pygame.mouse.get_pressed()[1]:
                  dx, dy = pygame.mouse.get_rel()

      for ball in balls:
         ball.update()
         ball.draw(screen)
         check_boundaries(screen, 800, 800, ball, score)
      
      for laser in lasers:
         laser.update()
         laser.draw(screen)
         contact_controls(laser, balls, score)
      
      check_laser_life(800, 800, lasers)

      score.draw(screen)

      # pygame.draw.line(screen, (0, 0, 0), (400, 800), pygame.mouse.get_pos())


      # flip() the display to put your work on screen
      pygame.display.flip()

      # limits FPS to 60
      # dt is delta time in seconds since last frame, used for framerate-
      # independent physics.
      dt = clock.tick(60) / 1000

      increment += 1
      if increment > max_increment:
         increment = 0
         balls.append(Ball(random.uniform(100., 700.), 0.))
      

   pygame.quit()


if __name__ == '__main__':
   pygame.init()
   screen = pygame.display.set_mode((800, 800))
   clock = pygame.time.Clock()

   # fonts = pygame.font.get_fonts()
   # for f in fonts:
   #  print(f)

   draw()
   pygame.quit()