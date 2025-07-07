import os
import json
import django


#Django的项目环境配置
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "hw1.settings")
django.setup()


from music.models import Singer, Song


#一个copilot建议我写的安全文件名函数
def safe_filename(name):
    return "".join(c for c in name if c.isalnum() or c in (' ', '_', '-')).strip()


#遍历文件夹，构建Singer和Song对象
data_dir = "data"
for filename in os.listdir(data_dir):
    if not filename.endswith(".json") or filename.startswith("song_"):
        continue
    filepath = os.path.join(data_dir, filename)
    with open(filepath, "r", encoding = "utf-8") as f:
        singer_data = json.load(f)
    singer = Singer.objects.create(
        name = singer_data["name"],
        intro = singer_data["intro"],
        img = singer_data["img"], 
        url = singer_data["url"]
    )
    song_names = singer_data.get("songlists", [])
    for song_name in song_names:
        song_filename = f"song_{safe_filename(song_name)}.json"
        song_path = os.path.join(data_dir, song_filename)
        with open(song_path, "r", encoding = "utf-8") as sf:
            song_data = json.load(sf)
        Song.objects.create(
            singer = singer,
            name = song_data["name"],
            lyrics = "\n".join(song_data.get("lyric", [])),
            url = song_data["url"],
            img = song_data["img"]
        )
