from django.core.management.base import BaseCommand
import csv, json
from reviews.models import RecordPair

class Command(BaseCommand):
    help = "Export all pairs to CSV with left/right JSON and decision metadata"

    def add_arguments(self, parser):
        parser.add_argument('--output', required=True, help='Output CSV path')

    def handle(self, *args, **options):
        out = options['output']
        qs = RecordPair.objects.all().order_by('original_index')
        with open(out, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=['original_index','decision','reviewer','reviewed_at','left_json','right_json'])
            writer.writeheader()
            for r in qs:
                writer.writerow({
                    'original_index': r.original_index,
                    'decision': r.decision,
                    'reviewer': r.reviewer.username if r.reviewer else '',
                    'reviewed_at': r.reviewed_at.isoformat() if r.reviewed_at else '',
                    'left_json': json.dumps(r.left, ensure_ascii=False),
                    'right_json': json.dumps(r.right, ensure_ascii=False),
                })
        self.stdout.write(self.style.SUCCESS(f'Exported {qs.count()} rows to {out}'))
