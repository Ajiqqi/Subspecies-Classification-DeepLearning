

from crawler import BingCatBreedCrawler, BaiduCatBreedCrawler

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
