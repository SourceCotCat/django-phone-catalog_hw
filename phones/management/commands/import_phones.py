import csv

from django.core.management.base import BaseCommand
from phones.models import Phone


class Command(BaseCommand):
    help = 'Import phones from CSV file'

    def add_arguments(self, parser):
        parser.add_argument('csv_file', type=str, help='Path to CSV file')

    def handle(self, *args, **options):
        csv_file_path = options['csv_file']
        with open(csv_file_path, 'r', encoding='utf-8') as csvfile:

            phone_reader = csv.DictReader(csvfile, delimiter=';')

            for row in phone_reader:
                if not row['id'].strip(): # скипаем строки с пустым id 
                    continue

                # Phone.objects.get_or_create()   Метод Djando - ищем объект в бд иначе создаем его
                phone, created = Phone.objects.get_or_create(
                    id=row['id'],
                    defaults={
                        'name': row['name'].strip(),
                        'image': row['image'].strip(),
                        'price': row['price'],
                        'release_date': row['release_date'],
                        'lte_exists': row['lte_exists'].lower() == 'true',
                        
                    }
                )

                if created:
                    self.stdout.write(f'Created phone: {phone.name}')  # .stdout.write Метод Djando - вывод сообщений в консоль 
                else:
                    self.stdout.write(f'Phone already exists: {phone.name}')