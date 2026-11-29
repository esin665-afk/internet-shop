from django.core.management.base import BaseCommand
from catalog.models import Category, Product
from django.core.management import call_command


class Command(BaseCommand):
    help = 'Load test data from fixture'

    def handle(self, *args, **kwargs):
        # Удаляем существующие данные
        Product.objects.all().delete()
        Category.objects.all().delete()
        self.stdout.write(self.style.WARNING('Existing data deleted'))

        # Загружаем данные из фикстуры
        call_command('loaddata', 'catalog/fixtures/data.json')
        self.stdout.write(self.style.SUCCESS('Test data loaded successfully'))
