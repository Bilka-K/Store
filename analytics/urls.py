from django.urls import path
from .views import stats_view, fill_db

urlpatterns = [
    path('', stats_view, name='stats'),
    path('import/', fill_db, name='fill_db'), # Ссылка для быстрой загрузки данных
]