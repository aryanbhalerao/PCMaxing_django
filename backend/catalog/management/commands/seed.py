from django.core.management import call_command
from django.core.management.base import BaseCommand

from catalog.models import Component


class Command(BaseCommand):
    help = "Seed the component catalog from the bundled fixture (idempotent)."

    def handle(self, *args, **options):
        existing = Component.objects.count()
        if existing:
            self.stdout.write(f"Clearing {existing} existing components...")
            Component.objects.all().delete()

        call_command("loaddata", "components", app_label="catalog")
        self.stdout.write(
            self.style.SUCCESS(f"Seeded {Component.objects.count()} components.")
        )
