"""实验四配套工具，学生只需调用两个函数。"""
from pathlib import Path
import jieba
from wordcloud import WordCloud

folder = Path(__file__).resolve().parent


def read_words(filename):
    text = (folder / filename).read_text(encoding="utf-8-sig")
    if filename == "sports.txt":
        return text.split()
    return [w for w in jieba.lcut(text) if len(w) >= 2 and w.isalpha()]


def show_result(counts, filename):
    if not counts:
        print("没有可统计的词，请检查文本。")
        return
    print("出现次数最多的词（最多显示10个）")
    for word, n in sorted(counts.items(), key=lambda item: -item[1])[:10]:
        print(word, n)
    font = input("中文字体路径（Windows 微软雅黑可按回车）：").strip().strip('"')
    cloud = WordCloud(font_path=font or "C:/Windows/Fonts/msyh.ttc",
                      width=900, height=500, background_color="white", random_state=42)
    cloud.generate_from_frequencies(counts)
    path = (folder / filename).with_suffix(".png")
    cloud.to_file(str(path))
    print("请打开", path)
