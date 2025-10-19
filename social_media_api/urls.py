from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Task 0: Djoser authentication endpoints
    # Provides: /auth/users/ (registration), /auth/users/me/, etc.
    path('auth/', include('djoser.urls')),
    # Provides: /auth/token/login/ (login) and /auth/token/logout/ (logout)
    path('auth/', include('djoser.urls.authtoken')),
]
