import pygame as pg
import random
class Ball:
  # private
  __v_x: float = 0.0
  __v_y: float = 0.0
  radius_min: float = 10.0
  # ---------------------------------------------------------------------------
  def __init__(self, x: float = 0.0, y: float = 0.0) -> None:
    self.x: float = x
    self.y: float = y
    self.radius: float = random.uniform(self.radius_min, 15.0 * self.radius_min)
    self.gravity_x: float = 0.0005 * random.random() - 0.00025
    self.gravity_y: float = 0.001
    self.damping: float = 0.1
    self.color: tuple[int] = (random.uniform(50, 255), random.uniform(50, 255), random.uniform(0, 255), 50)
    self.status: bool = True
  # ---------------------------------------------------------------------------
  def update(self):
    self.__v_x += (self.gravity_x * self.radius) * (1.0 - self.damping)
    self.__v_y += (self.gravity_y * self.radius) * (1.0 - self.damping)
    self.x += self.__v_x
    self.y += self.__v_y
  # ---------------------------------------------------------------------------
  def translate(self, dx: float = 0.0, dy: float = 0.0) -> None:
    self.x += dx
    self.y += dy
  # ---------------------------------------------------------------------------
  def get_velocity(self) -> tuple:
    return self.__v_x, self.__v_y
  # ---------------------------------------------------------------------------
  def set_velocity(self, vx: float = 0.0, vy: float = 0.0) -> None:
    self.__v_x = vx
    self.__v_y = vy
  # ---------------------------------------------------------------------------
  def scale_velocity(self, scale_x:float = 1.0, scale_y: float = 0.0) -> None:
    self.__v_x *= scale_x
    self.__v_y *= scale_y
  # ---------------------------------------------------------------------------
  def subdivide(self):
    self.radius = self.radius / 2.0
    if self.radius < self.radius_min:
      self.status = False
  # ---------------------------------------------------------------------------
  # ---------------------------------------------------------------------------
  # ---------------------------------------------------------------------------
  # ---------------------------------------------------------------------------
  # ---------------------------------------------------------------------------
  # ---------------------------------------------------------------------------
  def draw(self, screen) -> None:
    x_screen: pg.Vector2 = pg.Vector2(self.x, self.y)
    pg.draw.circle(screen, self.color, x_screen, self.radius, width=0)
    pg.draw.circle(screen, (0,0,0), x_screen, self.radius, width=2)
  # ---------------------------------------------------------------------------