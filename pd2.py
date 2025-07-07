import os
import json
import pandas as pd
import jieba
from wordcloud import WordCloud
import matplotlib.pyplot as plt

#这里的词云确实受到了AI的指导。
data_dir = './data'
song_files = [f for f in os.listdir(data_dir) if f.startswith('song_') and f.endswith('.json')]

# 提取所有歌词
lyrics_list = []
for filename in song_files:
    path = os.path.join(data_dir, filename)
    with open(path, 'r', encoding='utf-8') as f:
        data = json.load(f)
        lyric_lines = data.get('lyric', [])
        lyrics_list.append('\n'.join(lyric_lines))
all_lyrics = '\n'.join(lyrics_list)

# 使用jieba进行中文分词
words = jieba.lcut(all_lyrics)
words = [w for w in words if len(w) > 1 and w not in ['演唱', '作词', '作曲', '我们', '你们', '他们', '自己', '什么', '没有','编曲','音乐','翻唱','翻录','总监','制作人','录音','混音','母带','发行','专辑','歌曲']]
text = ' '.join(words)

# 创建词云对象
wordcloud = WordCloud(
    font_path = 'msyh.ttc',  
    width = 800,
    height = 600,
    background_color = 'white',
    max_words = 200
).generate(text)

# 显示词云图
plt.figure(figsize = (10, 8))
plt.imshow(wordcloud, interpolation = 'bilinear')
plt.axis('off')
plt.title("歌词词云", fontsize=20)
plt.tight_layout()
plt.show()
