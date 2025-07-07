import os
import json
import pandas as pd
import matplotlib.pyplot as plt

plt.rcParams['font.sans-serif'] = ['Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False

# 1. 读取所有 song_*.json 文件，合成 DataFrame
data_dir = './data'
dfs = []

#中文的一个二字词语平均翻译成英文是六个字母的单词。
for filename in os.listdir(data_dir):
    if filename.startswith('song_') and filename.endswith('.json'):
        filepath = os.path.join(data_dir, filename)
        with open(filepath, 'r', encoding = 'utf-8') as f:
            song_data = json.load(f)
            lyrics = song_data.get('lyric', [])
            lyrics_text = '\n'.join(lyrics)
            length = 0
            for ch in lyrics_text:
                if '\u4e00' <= ch <= '\u9fff':  # 中文
                    length += 3
                elif ch.isascii() and ch.isalpha():  # 英文字符
                    length += 1
                else:
                    length += 3
            dfs.append({
                'name': song_data.get('name', ''),
                'singer': song_data.get('singername', ''),
                'lyrics_length': length
            })

df = pd.DataFrame(dfs)

# 2. 计算每个歌手平均歌词长度
avg_lyrics_len = df.groupby('singer')['lyrics_length'].mean().sort_values(ascending = False)

# 3. 画柱状图，展示平均歌词长度前10的歌手
top10 = avg_lyrics_len.head(10)

plt.figure(figsize = (12, 6))
bars = plt.bar(top10.index, top10.values, color = 'grey')
plt.title('Top 10 歌手平均歌词长度（中文=3，英文=1）')
plt.xlabel('歌手')
plt.ylabel('平均歌词长度')
plt.xticks(rotation = 45, ha = 'right')
plt.ylim(0, max(top10.values) * 1.1)

for bar in bars:
    yval = bar.get_height()
    plt.text(bar.get_x() + bar.get_width() / 2, yval + 0.5, f'{yval:.1f}', ha = 'center', va = 'bottom')

plt.tight_layout()
plt.show()
