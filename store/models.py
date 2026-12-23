from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=120)
    slug = models.SlugField(unique=True, blank=True)

    class Meta:
        verbose_name_plural = "categories"

    def __str__(self):
        return self.name


class Product(models.Model):
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="products",
    )
    name = models.CharField(max_length=160)
    compatibility = models.CharField(max_length=200, blank=True)
    tagline = models.CharField(
        max_length=180,
        blank=True,
        help_text="Optionnel : sinon généré automatiquement selon le produit.",
    )
    price = models.PositiveIntegerField()
    in_stock = models.BooleanField(default=True)
    image = models.ImageField(upload_to="products/", blank=True, null=True)
    is_featured = models.BooleanField(default=False)
    badge = models.CharField(max_length=60, blank=True)
    whatsapp_url = models.URLField(blank=True)

    def __str__(self):
        return self.name

    @property
    def formatted_price(self) -> str:
        try:
            value = int(self.price)
        except (TypeError, ValueError):
            return ""
        return f"{value:,}".replace(",", ".")

    @property
    def spotlight_tagline(self) -> str:
        if self.tagline:
            return self.tagline

        cat_name = self.category.name.lower() if self.category else ""
        text = f"{cat_name} {self.name} {self.compatibility}".lower()

        if any(k in text for k in ("35w", "20w", "chargeur", "adaptateur", "pd", "gan")):
            return "Charge de 0–50 % en 30 minutes · Protège votre batterie."
        if any(k in text for k in ("magsafe", "aimant", "qi2", "sans fil")):
            return "Alignement magnétique net · Charge stable sans chauffe."
        if any(k in text for k in ("câble", "cable", "usb-c", "lightning", "tressé")):
            return "Transfert et charge réguliers · Connectique renforcée."
        if any(k in text for k in ("écouteur", "airpods", "audio", "casque")):
            return "Clarté vocale immédiate · Maintien confortable au quotidien."
        if any(k in text for k in ("coque", "étui", "verre", "protection")):
            return "Protection discrète des angles · Prise en main sûre."

        return "Pièce sélectionnée à l'unité · Contrôlée avant remise."