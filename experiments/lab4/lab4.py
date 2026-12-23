from text_tools import read_words, show_result


def main():
    name = input("请输入文件名（sports.txt 或 policy.txt）：").strip() or "sports.txt"

    words = read_words(name)
    print(f"文件：{name}")
    print(f"总词数：{len(words)}")
    print(f"不同项目数：{len(set(words))}")

    counts = {}
    for word in words:
        if word in counts:
            counts[word] += 1
        else:
            counts[word] = 1

    show_result(counts, name)


if __name__ == "__main__":
    main()
