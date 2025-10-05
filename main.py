import requests
from bs4 import BeautifulSoup

url = "https://news.ycombinator.com/"
response = requests.get(url)

if response.status_code == 200:
    soup = BeautifulSoup(response.text, "html.parser")
    basliklar = soup.select(".titleline a")[:30]  # ilk 30 başlık

    for i, baslik in enumerate(basliklar, start=1):
        print(f"{i}. {baslik.text}")
else:
    print("Veri alınamadı:", response.status_code)
