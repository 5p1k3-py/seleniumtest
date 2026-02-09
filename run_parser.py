import os
import django
import csv
import json
import pprint
from collections import OrderedDict

# Django Setup
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from scraperApp.parser_app import scrape_brain_product_local
from scraperApp.models import Product


def save_to_csv(ordered_data):
    """Saves data to results folder with formatted JSON."""
    folder = 'results'
    if not os.path.exists(folder):
        os.makedirs(folder)

    file_path = os.path.join(folder, f"{ordered_data['Product Code']}.csv")

    try:
        with open(file_path, 'w', newline='', encoding='utf-8-sig') as f:
            writer = csv.writer(f, delimiter=';')
            writer.writerow(['Parameter', 'Value'])
            for key, value in ordered_data.items():
                if isinstance(value, (list, dict)):
                    # Making JSON pretty inside the CSV cell
                    value = json.dumps(value, ensure_ascii=False, indent=4)
                writer.writerow([key, value])
        print(f"📊 CSV file saved: {file_path}")
    except Exception as e:
        print(f"❌ CSV error: {e}")


def main():
    print("🚀 Starting Parser...")
    data = scrape_brain_product_local()

    if data:
        # Data order as per requirements
        tz_output = OrderedDict([
            ('Full Product Name', data['full_name']),
            ('Color', data['color']),
            ('Memory Capacity', data['memory']),
            ('Manufacturer', data['brand']),
            ('Regular Price', data['price_regular']),
            ('Promo Price', data['price_promo']),
            ('All Product Images', data['images']),
            ('Product Code', data['product_code']),
            ('Reviews Count', data['reviews_count']),
            ('Screen Diagonal', data['screen_diagonal']),
            ('Display Resolution', data['screen_resolution']),
            ('Full Specifications Dictionary', data['specifications'])  # Full dict here
        ])

        print("\n" + "=" * 80)
        print("FINAL OUTPUT")
        print("=" * 80)

        for key, value in tz_output.items():
            if key == 'Full Specifications Dictionary':
                print(f"\n🔹 {key}:")
                # Using pprint to show the dictionary in console
                pprint.pprint(value, indent=4, width=100)
            elif key == 'All Product Images':
                print(f"🔹 {key}: {len(value)} images found")
            else:
                print(f"🔹 {key}: {value}")

        print("=" * 80)

        # Database operation
        try:
            Product.objects.update_or_create(
                product_code=data['product_code'],
                defaults={
                    'full_name': data['full_name'],
                    'color': data['color'],
                    'memory': data['memory'],
                    'brand': data['brand'],
                    'price_regular': data['price_regular'],
                    'price_promo': data.get('price_promo'),
                    'images': data['images'],
                    'reviews_count': data['reviews_count'],
                    'screen_diagonal': data['screen_diagonal'],
                    'screen_resolution': data['screen_resolution'],
                    'specifications': data['specifications'],
                }
            )
            print("✅ Database updated successfully.")
        except Exception as e:
            print(f"❌ DB error: {e}")

        save_to_csv(tz_output)


if __name__ == "__main__":
    main()