from django.utils import timezone
from datetime import timedelta
from django.db.models import Q
from webapp.models import Issue

month_ago = timezone.now() - timedelta(days=30)
query1 = Issue.objects.filter(
    status__name ='Done',
    updated_at__gte=month_ago
)

query2 = Issue.objects.filter(
    status__name__in = ['New', 'Done'],
    type__name__in=['Task', 'Bug']
)

query3 = Issue.objects.exclude(
    status__name='Done'
).filter(
    Q(summary__icontains='bug') | Q(type__name='Bug')
)