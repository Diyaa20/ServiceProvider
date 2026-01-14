from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    # All website pages (Home, Service Form, Vision, Terms, etc.)
    path('', include('website.urls')),
]
