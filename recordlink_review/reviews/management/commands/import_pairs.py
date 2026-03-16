from django.core.management.base import BaseCommand
import csv
from itertools import zip_longest
from reviews.models import RecordPair

class Command(BaseCommand):
    help = 'Import pairs from left and right csv files (zipz by row order)'

    def add_arguments(self, parser):
        parser.add_argument('--left', type=str, help='Path to left CSV file (e-register)')
        parser.add_argument('--right', type=str, help='Path to right CSV file (HDSS)')
        parser.add_argument('--start-index', type=int, default=0, help='Starting original_index value (default: 0)')

    def handle(self, *args, **options):
        left_path = options['left']
        right_path = options['right']
        start_idx = options['start_index']

        with open(left_path, newline='', encoding='utf-8') as lf, open(right_path, newline='', encoding='utf-8') as rf:
            left_reader = csv.DictReader(lf)
            right_reader = csv.DictReader(rf)
            count = 0
            for i, (lrow, rrow) in enumerate(zip_longest(left_reader, right_reader), start=start_idx):
                if lrow is None or rrow is None:
                    self.stdout.write(self.style.WARNING(f"Unequal lengths: stopped at index {i}"))
                    break
                RecordPair.objects.create(original_index=i, left=lrow, right=rrow)
                count += 1

        self.stdout.write(self.style.SUCCESS(f'Imported {count} pairs.'))

