from django.shortcuts import render, HttpResponse
from django.db.models import Sum, Count
from .models import LogEntry

# Твои исходные данные
LOGS_DATA = [
    "user1,iphone,view,1000",
    "user2,laptop,buy,1500",
    "user1,iphone,buy,1000",
    "user3,mouse,view,50",
    "user2,laptop,view,1500",
    "user1,case,view,20",
    "user4,monitor,buy,300",
    "user3,mouse,buy,50"
]

def fill_db(request):
    """Вспомогательная функция для заполнения БД из списка строк"""
    LogEntry.objects.all().delete()  # Очистим старое, чтобы не дублировать
    for line in LOGS_DATA:
        u_id, p_name, act, prc = line.split(',')
        LogEntry.objects.create(
            user_id=u_id,
            product_name=p_name,
            action=act,
            price=int(prc)
        )
    return HttpResponse("Данные успешно загружены в базу! Теперь перейдите на страницу /stats/")

def stats_view(request):
    """Основная логика аналитики"""
    # 1. Общая выручка
    total_revenue = LogEntry.objects.filter(action='buy').aggregate(Sum('price'))['price__sum'] or 0

    # 2. Топ покупателей
    top_buyers = LogEntry.objects.filter(action='buy') \
        .values('user_id') \
        .annotate(purchases=Count('id')) \
        .order_by('-purchases')

    # 3. Конверсия (товары, которые и просмотрены, и куплены)
    viewed = set(LogEntry.objects.filter(action='view').values_list('product_name', flat=True))
    bought = set(LogEntry.objects.filter(action='buy').values_list('product_name', flat=True))
    conversion_products = viewed.intersection(bought)

    # 4. Уникальные товары
    unique_count = LogEntry.objects.values('product_name').distinct().count()

    context = {
        'total_revenue': total_revenue,
        'top_buyers': top_buyers,
        'conversion_products': conversion_products,
        'unique_count': unique_count,
    }
    return render(request, 'analytics/stats.html', context)