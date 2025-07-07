import os
import json
import pandas as pd
import matplotlib.pyplot as plt


plt.rcParams['font.sans-serif'] = ['Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False

data_dir = './data'
records = []

for filename in os.listdir(data_dir):
    if filename.startswith('song_') and filename.endswith('.json'):
        path = os.path.join(data_dir, filename)
        with open(path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            singer = data.get('singername', '')
            img = data.get('img', '')
            is_missing = (not img) or img.strip() == 'img/default.jpg'
            records.append({
                'singer': singer,
                'missing_cover': int(is_missing)
            })


df = pd.DataFrame(records)

#统计
singer_missing_counts = df.groupby('singer')['missing_cover'].sum()
distribution = singer_missing_counts.value_counts().sort_index()
print("每位歌手缺失封面数量的分布：")
print(distribution)

#绘制柱状图
plt.figure(figsize = (10, 6))
bars = plt.bar(distribution.index.astype(str), distribution.values, color='grey')
plt.title('歌手缺失封面数量的分布')
plt.xlabel('缺失的封面数量')
plt.ylabel('歌手数量')
for bar in bars:
    yval = bar.get_height()
    plt.text(bar.get_x() + bar.get_width() / 2, yval + 0.2, f'{int(yval)}', ha = 'center', va = 'bottom')
plt.tight_layout()
plt.show()
