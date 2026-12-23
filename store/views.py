from django.shortcuts import render
from .models import Product


def home(request):
    products = Product.objects.filter(in_stock=True)
    hero_product = (
        products.filter(price=15999).first()
        or products.filter(is_featured=True).first()
        or products.first()
    )
    return render(
        request,
        "store/index.html",
        {
            "hero_product": hero_product,
            "featured_products": products.filter(is_featured=True),
            "products": products,
        },
    )