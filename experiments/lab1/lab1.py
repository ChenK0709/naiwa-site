import turtle as t
from stars import draw_stars


def main():
    while True:
        try:
            u = int(input("请输入每格像素数 u（10～20 的整数）："))
            if 10 <= u <= 20:
                break
            print("输入超出范围，请输入 10～20 之间的整数。")
        except ValueError:
            print("请输入整数。")

    width = 30 * u
    height = 20 * u
    area = width * height

    print(f"每格像素数 u = {u}")
    print(f"旗面宽 = 30 × {u} = {width} 像素")
    print(f"旗面高 = 20 × {u} = {height} 像素")
    print(f"旗面面积 = {width} × {height} = {area} 平方像素")

    t.setup(720, 520)
    t.title(f"五星红旗 u={u}")
    t.speed(0)
    t.pensize(2)

    # 旗面左上角；宽 30u，高 20u
    t.penup()
    t.goto(-15 * u, 10 * u)
    t.pendown()
    t.color("red")
    t.begin_fill()
    for _ in range(2):
        t.forward(30 * u)
        t.right(90)
        t.forward(20 * u)
        t.right(90)
    t.end_fill()

    # 配套模块负责画五颗五角星
    draw_stars(u)

    t.hideturtle()
    t.done()


if __name__ == "__main__":
    main()
