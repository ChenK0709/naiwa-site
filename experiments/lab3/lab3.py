def subtotal(price, quantity):
    """返回单价 × 数量的小计。"""
    return price * quantity


def pay(total):
    """满 20 元减 2 元，只减一次；不满 20 元按原价。"""
    if total >= 20:
        return total - 2
    return total


def main():
    pens = int(input("请输入笔的数量："))
    notebooks = int(input("请输入本子的数量："))

    pen_total = subtotal(2, pens)
    notebook_total = subtotal(5, notebooks)
    original = pen_total + notebook_total
    actual = pay(original)

    print("-------- 文具店购物小票 --------")
    print(f"笔：{pens} 支 × 2 元，小计 {pen_total} 元")
    print(f"本子：{notebooks} 本 × 5 元，小计 {notebook_total} 元")
    print(f"原价：{original} 元")
    print(f"实付：{actual} 元")
    print("-------------------------------")


if __name__ == "__main__":
    main()
