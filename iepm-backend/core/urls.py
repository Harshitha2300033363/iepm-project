from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    # Admin Panel
    path('admin/', admin.site.urls),

    # All API routes handled inside api/urls.py
    path('api/', include('api.urls')),
]