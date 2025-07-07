import os
os.environ['HTTP_PROXY'] = ''
os.environ['HTTPS_PROXY'] = ''
import requests
from bs4 import BeautifulSoup
import random
import time
import json
import re


#图片保存本地的函数
def download_image(url, save_path):
    try:
        resp = requests.get(url, timeout = 10)
        if resp.status_code == 200:
            with open(save_path, "wb") as f:
                f.write(resp.content)
            return True
        else:
            print("error:", resp.status_code, url)
    except Exception as e:
        print(e)
    return False


#爬虫的请求部分的准备
head = "https://www.kugou.com/yy/singer/index/"
tail = "-all-1.html"
url = []
for i in range(1, 6):
    url.append(head + str(i) + tail)
header = {
    "accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "accept-encoding": "gzip, deflate, br",
    "accept-language": "zh-CN,zh;q=0.9",
    "connection": "keep-alive",
    "referer": "https://www.kugou.com/",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36",
    "sec-ch-ua": '"Google Chrome";v="138", "Chromium";v="138", "Not=A)Brand";v="99"',
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": '"Windows"',
    "sec-fetch-dest": "document",
    "sec-fetch-mode": "navigate",
    "sec-fetch-site": "same-origin",
    "Cookie": "kg_mid=2709b7fcfa39bb71dc8aa9d8ea50eed2; Hm_lvt_aedee6983d4cfc62f509129360d6bb3d=1751176063; HMACCOUNT=F99E1A897A42B343; kg_dfid=2mRewp1A6biM3cSZRX1LRjhn; kg_dfid_collect=d41d8cd98f00b204e9800998ecf8427e; KuGoo=KugooID=1227326686&KugooPwd=B330BF50F1148FACFFC1764C73382E65&NickName=%u0031&Pic=http://imge.kugou.com/kugouicon/165/20180115/20180115152224370256.jpg&RegState=1&RegFrom=&t=951544fec7f5d2eab4b2ac8de89bcff88376fe1425c6d99e16b5ea9f99266d0b&a_id=1014&ct=1751612559&UserName=%u006b%u0067%u006f%u0070%u0065%u006e%u0031%u0032%u0032%u0037%u0033%u0032%u0036%u0036%u0038%u0036&t1=; KugooID=1227326686; t=951544fec7f5d2eab4b2ac8de89bcff88376fe1425c6d99e16b5ea9f99266d0b; a_id=1014; UserName=kgopen1227326686; mid=2709b7fcfa39bb71dc8aa9d8ea50eed2; dfid=2mRewp1A6biM3cSZRX1LRjhn; kg_mid_temp=2709b7fcfa39bb71dc8aa9d8ea50eed2; Hm_lpvt_aedee6983d4cfc62f509129360d6bb3d=1751621488"
}


headers = [header]


#歌手名字与url列表
singerhrefs = []
singernames = []
#歌曲名字与url列表
songhrefs = []
songnames = []


#百余位歌手名字与url的获取
time.sleep(random.uniform(0.5, 1.5))
resp = requests.get(url[2], headers = random.choice(headers))
soup = BeautifulSoup(resp.text, "lxml")
link = soup.find_all("a")
for a in link:
    if "/singer/info/" in a["href"]:
        singernames.append(a.text)
        singerhrefs.append(a["href"])
        


time.sleep(random.uniform(0.5, 1.5))
resp = requests.get(url[3], headers = random.choice(headers))
soup = BeautifulSoup(resp.text, "lxml")
link = soup.find_all("a")
for a in link:
    if "/singer/info/" in a["href"]:
        singernames.append(a.text)
        singerhrefs.append(a["href"])


#歌手的简介与图片列表
intros = []
imgs = []



for i in range(len(singernames)):
    #获得歌手的简介与图片
    resp = requests.get(singerhrefs[i], headers = random.choice(headers))
    soup = BeautifulSoup(resp.text, "lxml")
    intro = soup.find_all("p")
    img = soup.find_all("img")
    intros.append(intro[0].text)
    if len(img) > 3 and "_src" in img[3].attrs:
        save_path = "img/singer/" + "".join(c for c in singernames[i] if c.isalnum() or c in (' ', '_', '-')).strip() + ".jpg"
        download_image(img[3]["_src"], save_path)
        imgs.append(save_path)
    else:
        imgs.append("img/default.jpg")
    #该歌手的歌曲的名字与url的列表
    thishrefs = []
    thisnames = []
    #获得歌手的20首歌曲的名称与url
    with open("see.txt", "w", encoding="utf-8") as f:
        f.write(soup.prettify())
    div = soup.find("div", id="content")
    if div:
        ul = div.find("ul")
        if ul:
            lis = ul.find_all("li", limit = 20) 
            for li in lis:
                a = li.find("a")
                if a and a.get("href"):
                    text_span = a.find("span", class_="text")
                    if text_span:
                        name = text_span.get("title", "").strip()
                        href = a["href"]
                        thisnames.append(name)
                        thishrefs.append(href)
    songhrefs.append(thishrefs)
    songnames.append(thisnames)
    

#为百余位歌手创建各自的json文件以便于调用
for i in range(len(singernames)):
    safe_name = "".join(c for c in singernames[i] if c.isalnum() or c in (' ', '_', '-')).strip()
    filename = f"data/singer_{safe_name}.json"
    singer = {
        "name": singernames[i],
        "url": singerhrefs[i],
        "intro": intros[i],
        "img": imgs[i],
        "songlists": songnames[i],
        "songhrefs": songhrefs[i]
    }
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(singer, f, ensure_ascii = False, indent = 2)


lyrics = []
albumcovers = []


#爬取歌词，图片等（酷狗PC端没有评论功能）
for hrefs in songhrefs:
    for href in hrefs:
        resp = requests.get(href, headers = random.choice(headers))
        #获得var data
        soup = BeautifulSoup(resp.text, "lxml")
        script = soup.find("script")
        pattern = r'dataFromSmarty\s*=\s*(\[.*?\])\s*,'
        match = re.search(pattern, script.text, re.DOTALL)
        if match:
            json_str = match.group(1)
            data = json.loads(json_str)
            song_info = data[0]
            hash_val = song_info["hash"]
            timelength = song_info["timelength"]


        #获得专辑封面
        div1 = soup.find("div")
        div2 = div1.find("div", class_ = "content")
        div3 = div2.find("div")
        div4 = div3.find("div")
        div5 = div4.find("div")
        img = div5.find("img")
        if img and "src" in img.attrs:
            save_path = "img/song/" + "".join(c for c in songnames[songhrefs.index(hrefs)][hrefs.index(href)] if c.isalnum() or c in (' ', '_', '-')).strip() + ".jpg"
            download_image(img["src"], save_path)
            cover = save_path
        else:
            cover = "img/default.jpg"


        #获得歌词
        url = f'https://m.kugou.com/app/i/krc.php?cmd=100&hash={hash_val}&timelength={timelength}'
        resplyr = requests.get(url, headers = random.choice(headers))
        lyr = []
        resplyr_text = resplyr.text.encode('latin1').decode('utf-8')
        for line in resplyr_text.splitlines():
            text = re.sub(r'\[.*?\]', '', line).strip()
            if text:
                lyr.append(text)

        
        #构造歌曲json
        safe_name = "".join(c for c in songnames[songhrefs.index(hrefs)][hrefs.index(href)] if c.isalnum() or c in (' ', '_', '-')).strip()
        filename = f"data/song_{safe_name}.json"
        song = {
            "name": songnames[songhrefs.index(hrefs)][hrefs.index(href)],
            "singername": singernames[songhrefs.index(hrefs)],
            "lyric": lyr,
            "img": cover,
            "url": href
            }
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(song, f, ensure_ascii = False, indent = 2)
        


