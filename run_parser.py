import os
import django
import pprint

# Django settings
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from scraperApp.parser_app import scrape_brain_product_local
from scraperApp.models import Product

def main():
    print("🚀 Starting Parser...")
    url = "https://brain.com.ua/ukr/Mobilniy_telefon_Apple_iPhone_16_Pro_Max_256GB_Black_Titanium-p1145443.html "

    data = scrape_brain_product_local()
    if data:
        print("\n--- Data for DB (Pretty Print) ---")
        db_entry = {
                'name': data.get('full_name'),
                'code': data.get('product_code'),
                'price': data.get('price_regular'),
                'brand': data.get('brand'),
                'color': data.get('color'),
                'memory': data.get('memory'),
                'images': data.get('images', []),
                'specifications': data.get('specifications', {})
            }
        pprint.pprint(db_entry, indent=4, width=120)

        product_obj, created = Product.objects.update_or_create(
                product_code=data['product_code'],
                defaults={
                    'full_name': data['full_name'],
                    'price_regular': data['price_regular'],
                    'brand': data['brand'],
                    'color': data['color'],
                    'memory': data['memory'],
                    'specifications': data['specifications'],
                    'images': data['images'],
                }
            )
        print("\n✅ Saved to DB" if created else "\n🔄 Updated in DB")


if __name__ == "__main__":
    main()