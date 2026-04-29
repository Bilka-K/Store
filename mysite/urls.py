from django.contrib import admin
from django.urls import path, include  # 1. Добавь сюда слово include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('stats/', include('analytics.urls')), # 2. Добавь эту строку
]