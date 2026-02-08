import os
import requests
from bs4 import BeautifulSoup

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:126.0) Gecko/20100101 Firefox/126.0',
    'Accept-Language': 'en-US,en;q=0.9',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8',
    'Referer': 'https://www.google.com/',
    'Connection': 'keep-alive',
}

# def download_html(url):
#     try:
#         session = requests.Session()
#         r = session.get(url, headers=HEADERS, timeout=15)
#         r.encoding = 'utf-8'
#         if r.status_code == 200:
#             with open('page.html', 'w', encoding='utf-8') as f:
#                 f.write(r.text)
#             return True
#         return False
#     except Exception as e:
#         print(f"❌ Ошибка скачивания: {e}")
#         return False

def scrape_brain_product_local():
    file_path = 'page.html'
    if not os.path.exists(file_path):
        return None

    with open(file_path, 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f.read(), 'html.parser')

    main_data = soup.find('div', class_="container br-container-main br-container-prt product-content-wrapper")
    if not main_data: return None

    data = {
        'full_name': main_data.get('data-name'),
        'price_regular': main_data.get('data-price'),
        'product_code': main_data.get('data-code'),
        'brand': main_data.get('data-vendor'),
        'articul': main_data.get('data-articul'),
        'specifications': {},
        'images': []
    }

    # Картинки
    container = soup.find('div', class_='br-prs-s br-image-links')
    if container:
        data['images'] = [img.get('src') or img.get('data-src') for img in container.find_all('img')]

    # Характеристики
    chr_items = soup.find_all('div', class_='br-pr-chr-item')
    for item in chr_items:
        for row in item.find_all('div'):
            spans = row.find_all('span')
            if len(spans) >= 2:
                key = spans[0].get_text(strip=True).replace(':', '')
                val = ' '.join(spans[1].get_text(strip=True).split())
                data['specifications'][key] = val

    data['color'] = data['specifications'].get('Колір', '')
    data['memory'] = data['specifications'].get("Вбудована пам'ять", '')
    return data