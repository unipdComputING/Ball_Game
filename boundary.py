import pygame as pg
from ball import Ball
from laser import Laser
from score import Score

def text_objects(text, font):
    textSurface = font.render(text, True, (255, 0, 0))
    return textSurface, textSurface.get_rect()

# -----------------------------------------------------------------------------

def check_boundaries(screen, width: float, height: float, ball, score: Score) -> None:
  if ball.x - ball.radius < 0.0:
    ball.translate(dx = ball.radius - ball.x)
    ball.scale_velocity(scale_x = -1.0)
  if ball.x + ball.radius > width:
    ball.translate(dx = width - (ball.x + ball.radius))
    ball.scale_velocity(scale_x = -1.0)
  if ball.y + ball.radius > height:
    ball.translate(dy = height - (ball.y + ball.radius))
    ball.scale_velocity(scale_y = -1.0)
    score.life -= 1

    if score.life < 0:
      while True:
          for event in pg.event.get():
              #print(event)
              if event.type == pg.QUIT:
                  pg.quit()
                  quit()

# -----------------------------------------------------------------------------

def check_laser_life(width: float, height: float, lasers: list[Laser]) -> None:
  for i in range(len(lasers)-1, -1, -1):
    if lasers[i].x < 0.0 or lasers[i].x > width or lasers[i].y < 0.0 or lasers[i].y > height:
      lasers.pop(i)