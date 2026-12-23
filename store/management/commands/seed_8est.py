from pathlib import Path
from urllib.parse import quote
from django.conf import settings
from django.core.files import File
from django.core.management.base import BaseCommand
from store.models import Category, Product


class Command(BaseCommand):
    help = "Importe les articles 8EST TECH depuis media/products"

    def handle(self, *args, **options):
        base_media = Path(settings.MEDIA_ROOT) if settings.MEDIA_ROOT else Path(settings.BASE_DIR) / "media"
        media_products = base_media / "products"

        cat, _ = Category.objects.get_or_create(
            slug="certifie-apple",
            defaults={"name": "Certifié Apple"},
        )

        items = [
            ("1.png", "Câble iPhone", 7999),
            ("2.png", "Câble iPhone 35W Certifié Apple", 10999),
            ("3.png", "Câble iPhone 60W Certifié Apple", 12999),
            ("4.png", "Chargeur iPhone 35W + Câble", 15999),
            ("5.png", "Boîtier iPhone 35W Certifié Apple", 12999),
            ("6.png", "Chargeur MagSafe Certifié Apple", 21999),
        ]

        for filename, name, price in items:
            src = media_products / filename
            if not src.exists():
                self.stdout.write(self.style.WARNING(f"Introuvable : {src}"))
                continue

            product, created = Product.objects.get_or_create(
                name=name,
                defaults={
                    "category": cat,
                    "price": price,
                    "whatsapp_url": f"https://wa.me/261341430422?text={quote(f'Bonjour 8EST Tech, {name} ({price} Ar) m intéresse.')}",
                },
            )
            if created or not product.image:
                with src.open("rb") as f:
                    product.image.save(filename, File(f), save=True)
            else:
                product.price = price
                product.save()

        self.stdout.write(self.style.SUCCESS("Importation des produits 8EST TECH terminée !"))