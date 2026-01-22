

from crawler import BingCatBreedCrawler, BaiduCatBreedCrawler



import time

def main():
    # Each engine has its own keywords
    breeds = [
        {
            "name": "siamese",
            "bing": "siamese+cat",
            "baidu": "暹罗猫"
        },
        {
            "name": "maine_coon",
            "bing": "maine+coon+cat",
            "baidu": "缅因猫"
        },
        {
            "name": "bengal",
            "bing": "bengal+cat",
            "baidu": "孟加拉猫"
        },
        {
            "name": "persian",
            "bing": "persian+cat",
            "baidu": "波斯猫"
        }
    ]
    crawlers = []
    for breed in breeds:
        crawlers.append(BingCatBreedCrawler(breed["name"], breed["bing"], f"images/{breed['name']}/bing"))
        crawlers.append(BaiduCatBreedCrawler(breed["name"], breed["baidu"], f"images/{breed['name']}/baidu"))
    start_time = time.time()
    for crawler in crawlers:
        print(f"Crawling images for {crawler.breed_name}...")
        crawler.download_images(limit=125)
    elapsed = time.time() - start_time
    print(f"\nTotal crawling time: {elapsed:.2f} seconds.")

if __name__ == "__main__":
    main()

def main():
    breeds = [
        ("siamese", "siamese+cat"),
        ("maine_coon", "maine+coon+cat"),
        ("bengal", "bengal+cat"),
        ("persian", "persian+cat")
    ]
    crawlers = []
    for breed, query in breeds:
        crawlers.append(BingCatBreedCrawler(breed, query, f"images/{breed}/bing"))
        crawlers.append(BaiduCatBreedCrawler(breed, query, f"images/{breed}/baidu"))
    for crawler in crawlers:
        print(f"Crawling images for {crawler.breed_name}...")
        crawler.download_images(limit=125)

if __name__ == "__main__":
    main()
