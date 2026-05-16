# core/urls.py
from django.contrib import admin # [cite: 325]
from django.urls import path, include # [cite: 326]

urlpatterns = [
    path('admin/', admin.site.urls), # [cite: 328]
    path('api/', include('tasks.urls')), # [cite: 329, 330]
]