import math
import turtle as t


def star(x, y, radius, tx, ty):
    """中心 (x,y)，外半径 radius，一个外顶点朝向 (tx,ty)。"""
    angle = math.atan2(ty - y, tx - x)
    ratio = (3 - math.sqrt(5)) / 2
    t.color("yellow")
    t.penup()
    t.goto(x + radius * math.cos(angle), y + radius * math.sin(angle))
    t.pendown()
    t.begin_fill()
    for i in range(1, 11):
        a = angle + i * math.pi / 5
        r = radius if i % 2 == 0 else radius * ratio
        t.goto(x + r * math.cos(a), y + r * math.sin(a))
    t.end_fill()
    t.penup()

def draw_stars(u):
    """旗面宽30u、高20u，中心在画布原点。"""
    x, y = -10*u, 5*u
    star(x, y, 3*u, x, y+u)
    star(-5*u, 8*u, u, x, y)
    star(-3*u, 6*u, u, x, y)
    star(-3*u, 3*u, u, x, y)
    star(-5*u, 1*u, u, x, y)
