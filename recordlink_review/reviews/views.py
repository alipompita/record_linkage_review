import json
from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse, HttpResponseNotAllowed
from django.utils import timezone
from .models import RecordPair

def review_next(request):
    #show first unreviewed record pair (or a friendly message if none left)
    record = RecordPair.objects.filter(decision='unreviewed').order_by('original_index').first()
    if not record:
        return render(request, 'reviews/completed.html', {})
    left_items = list(record.left.items())
    right_items = list(record.right.items())
    return render(request, 'reviews/review.html', {
        'record': record,
        'left_items': left_items,
        'right_items': right_items,
    })

def review_detail(request, pk):
    record = get_object_or_404(RecordPair, pk=pk)
    left_items = list(record.left.items())
    right_items = list(record.right.items())
    return render(request, 'reviews/review.html', {
        'record': record,
        'left_items': left_items,
        'right_items': right_items,
    })

def review_update(request, pk):
    if request.method != 'POST':
        return HttpResponseNotAllowed(['POST'])
    record = get_object_or_404(RecordPair, pk=pk)
    
    # accept JSON or form
    if request.content_type == 'application/json':
        payload = json.loads(request.body.decode('utf-8'))
        decision = payload.get('decision')
    else:
        decision = request.POST.get('decision')

    if decision not in ['match', 'possible-match', 'mismatch']:
        return JsonResponse({'error': 'Invalid decision'}, status=400)
    
    record.decision = decision
    if request.user.is_authenticated:
        record.reviewer = request.user
    record.reviewed_at = timezone.now()
    record.save()
    return JsonResponse({'status': 'ok'})
