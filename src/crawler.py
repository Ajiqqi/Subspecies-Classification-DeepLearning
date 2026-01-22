import os
import requests
from bs4 import BeautifulSoup
from PIL import Image
from io import BytesIO
import time

class CatBreedCrawler:
    def __init__(self, breed_name, output_dir):
        self.breed_name = breed_name
        self.output_dir = output_dir
        os.makedirs(self.output_dir, exist_ok=True)

    def fetch_image_urls(self, limit=125):
        raise NotImplementedError

    def download_images(self, limit=125):
        urls = self.fetch_image_urls(limit)
        count = 0
        for idx, url in enumerate(urls):
            try:
                response = requests.get(url, timeout=10)
                img = Image.open(BytesIO(response.content))
                img.save(os.path.join(self.output_dir, f"{self.breed_name}_{idx+1}.jpg"))
                print(f"Downloaded: {url}")
                count += 1
                if count >= limit:
                    break
            except Exception as e:
                print(f"Failed to download {url}: {e}")
            time.sleep(0.1)

class BingCatBreedCrawler(CatBreedCrawler):
    def __init__(self, breed_name, query, output_dir):
        super().__init__(breed_name + "_bing", output_dir)
        self.query = query

    def fetch_image_urls(self, limit=125):
        urls = []
        page = 0
        while len(urls) < limit:
            url = f"https://www.bing.com/images/async?q={self.query}&first={page*35}&count=35"
            headers = {"User-Agent": "Mozilla/5.0"}
            try:
                resp = requests.get(url, headers=headers, timeout=10)
                soup = BeautifulSoup(resp.text, "html.parser")
                imgs = soup.find_all("a", class_="iusc")
                for img in imgs:
                    m = img.get("m")
                    if m:
                        import json
                        try:
                            m_json = json.loads(m)
                            img_url = m_json.get("murl")
                            if img_url and img_url not in urls:
                                urls.append(img_url)
                                if len(urls) >= limit:
                                    break
                        except Exception:
                            continue
            except Exception as e:
                print(f"Bing fetch error: {e}")
                break
            page += 1
            time.sleep(0.5)
        return urls[:limit]

class BaiduCatBreedCrawler(CatBreedCrawler):
    def __init__(self, breed_name, query, output_dir):
        super().__init__(breed_name + "_baidu", output_dir)
        self.query = query

    def fetch_image_urls(self, limit=125):
        urls = []
        page = 0
        consecutive_errors = 0
        max_errors = 3
        while len(urls) < limit and consecutive_errors < max_errors:
            url = f"https://image.baidu.com/search/acjson?tn=resultjson_com&logid=&ipn=rj&ct=201326592&is=&fp=result&queryWord={self.query}&cl=2&lm=-1&ie=utf-8&oe=utf-8&st=-1&ic=0&word={self.query}&pn={page*30}&rn=30"
            headers = {"User-Agent": "Mozilla/5.0"}
            try:
                resp = requests.get(url, headers=headers, timeout=10)
                import json
                data = json.loads(resp.text)
                found = False
                if "data" in data:
                    for item in data["data"]:
                        img_url = item.get("middleURL")
                        if img_url and img_url not in urls:
                            urls.append(img_url)
                            found = True
                            if len(urls) >= limit:
                                break
                if not found:
                    consecutive_errors += 1
                else:
                    consecutive_errors = 0
            except Exception as e:
                print(f"Baidu fetch error: {e}")
                consecutive_errors += 1
            page += 1
            time.sleep(0.5)
        if consecutive_errors >= max_errors:
            print(f"Stopped Baidu crawling after {max_errors} consecutive errors.")
        return urls[:limit]
