from django.db import models


class Component(models.Model):
    """A PC component (CPU, GPU, RAM, ...) available in the catalog.

    Mirrors the original Supabase `components` table:
    id, category, name, price (INR), details (JSON spec map).
    """

    category = models.CharField(max_length=50)
    name = models.CharField(max_length=150)
    price = models.IntegerField()
    details = models.JSONField(null=True, blank=True)

    class Meta:
        db_table = "components"
        # Matches the original `idx_category_price` index.
        indexes = [models.Index(fields=["category", "price"], name="idx_category_price")]
        ordering = ["category", "price"]

    def __str__(self) -> str:
        return f"{self.category}: {self.name}"
