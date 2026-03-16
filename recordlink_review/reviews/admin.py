from django.contrib import admin
from .models import RecordPair

# Register your models here.
@admin.register(RecordPair)
class RecordPairAdmin(admin.ModelAdmin):
    list_display = ('pk', 'original_index', 'score', 'decision', 'reviewer', 'reviewed_at')
    list_filter = ('decision', 'reviewer')
    search_fields = ('left', 'right')
    