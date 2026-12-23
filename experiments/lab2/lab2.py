def grade(score):
    """按 0～100 的整数返回成绩等级。"""
    if 90 <= score <= 100:
        return "优秀"
    elif 60 <= score <= 89:
        return "及格"
    else:
        return "不及格"


def main():
    total = 0
    pass_count = 0

    for i in range(1, 6):
        score = int(input(f"请输入第{i}位同学的成绩（0～100）："))
        level = grade(score)
        print(f"第{i}位同学：{score} 分，等级：{level}")

        total += score
        if score >= 60:
            pass_count += 1

    average = total / 5
    print(f"总分：{total}")
    print(f"平均分：{average:.1f}")
    print(f"及格人数：{pass_count}")


if __name__ == "__main__":
    main()
