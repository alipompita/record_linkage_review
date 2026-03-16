from django.db import models
from django.conf import settings

# Create your models here.
class RecordPair(models.Model):
    original_index = models.IntegerField(null=True, blank=True)
    left = models.JSONField() # e-register record
    right = models.JSONField() # HDSS record
    score = models.FloatField(null=True, blank=True)
    decision = models.CharField(
        max_length=20,
        choices=[
            ('unreviewed', 'Unreviewed'),
            ('match', 'Match'),
            ('possible-match', 'possible-Match'),
            ('mismatch', 'Mismatch'),
        ],
        default='unreviewed'
    )
    reviewer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        on_delete=models.SET_NULL
    )
    reviewed_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"Pair #{self.pk} idx={self.original_index} ({self.decision})"
