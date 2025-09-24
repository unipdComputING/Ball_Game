import math
import copy
from ball import Ball
from laser import Laser
from score import Score
# -----------------------------------------------------------------------------
def distance(particle_00, particle_01) -> float:
  dx: float = particle_01.x - particle_00.x
  dy: float = particle_01.y - particle_00.y
  return math.sqrt(dx * dx + dy * dy)
# -----------------------------------------------------------------------------
def contact_controls(laser: Laser, balls: list[Ball], score: Score) -> None:
  if laser.status == False:
    return
  contact_id: list[int] = []
  for i, ball in enumerate(balls):
    dist: float = distance(laser, ball)
    if dist < (laser.radius + ball.radius):
      laser.life -= 1
      if laser.life <= 0:
        laser.status = False
      contact_id.append(i)
      score.add_score()
      break
  
  for id in range(len(contact_id) - 1, -1, -1):
    i: int = contact_id[id]
    ball = copy.deepcopy(balls[i])
    balls.pop(i)
    # velocity
    (vx, vy) = ball.get_velocity()
    (laser_vx, laser_vy) = laser.get_velocity()
    new_vx = (vx * (ball.radius - laser.radius) + 2.0 * laser.radius * laser_vx) / (ball.radius + laser.radius)
    new_vy = (vy * (ball.radius - laser.radius) + 2.0 * laser.radius * laser_vy) / (ball.radius + laser.radius)
    ball.set_velocity(new_vx, new_vy)
    ball.subdivide()
    if ball.status == True:
      radius = ball.radius
      ball.x -= radius
      balls.append(copy.deepcopy(ball))
      ball.x += 2.0 * radius
      balls.append(copy.deepcopy(ball))

# -----------------------------------------------------------------------------
# -----------------------------------------------------------------------------
# -----------------------------------------------------------------------------
# -----------------------------------------------------------------------------
# -----------------------------------------------------------------------------
# -----------------------------------------------------------------------------
# -----------------------------------------------------------------------------
# -----------------------------------------------------------------------------
