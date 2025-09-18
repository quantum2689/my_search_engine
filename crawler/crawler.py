import requests
from bs4 import BeautifulSoup

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/111.0.0.0 Safari/537.36"
}

response = requests.get('https://en.wikipedia.org/wiki/Little_pied_cormorant', headers=headers)
soup = BeautifulSoup(response.text, 'html.parser')

links = soup.find_all('a')
for title in links:
    print(title.get_text())