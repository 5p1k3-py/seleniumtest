import os
from bs4 import BeautifulSoup

def scrape_brain_product_local():
    file_path = 'page.html'
    if not os.path.exists(file_path):
        return None

    with open(file_path, 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f.read(), 'html.parser')

    main_data = soup.find('div', class_="container br-container-main br-container-prt product-content-wrapper")
    if not main_data:
        return None

    # 1. Scraping all technical specs into a dictionary
    all_specs = {}
    chr_items = soup.find_all('div', class_='br-pr-chr-item')
    for item in chr_items:
        for row in item.find_all('div'):
            spans = row.find_all('span')
            if len(spans) >= 2:
                key = spans[0].get_text(strip=True).replace(':', '')
                val = ' '.join(spans[1].get_text(strip=True).split())
                all_specs[key] = val

    # 2. Extracting image links
    images = []
    container = soup.find('div', class_='br-prs-s br-image-links')
    if container:
        images = list(set([img.get('src') or img.get('data-src') for img in container.find_all('img')]))

    # 3. Promo price and reviews
    price_promo_tag = soup.find('span', class_='br-pr-pp-price-count')
    reviews_tag = soup.find('span', class_='br-pr-rev-count')

    # Mapping to final data object
    data = {
        'full_name': main_data.get('data-name'),
        'brand': main_data.get('data-vendor'),
        'product_code': main_data.get('data-code'),
        'price_regular': main_data.get('data-price'),
        'price_promo': price_promo_tag.get_text(strip=True).replace(' ', '') if price_promo_tag else None,
        'reviews_count': reviews_tag.get_text(strip=True) if reviews_tag else '0',
        'images': images,
        'color': all_specs.get('Колір', ''),
        'memory': all_specs.get("Вбудована пам'ять", ''),
        'screen_diagonal': all_specs.get('Діагональ екрану', ''),
        'screen_resolution': all_specs.get('Роздільна здатність екрану', ''),
        'specifications': all_specs
    }
    return data