from django.contrib import admin
from django.urls import path, include
from rest_framework import permissions
from drf_yasg import openapi
from drf_yasg.views import get_schema_view

schema_view = get_schema_view(
    openapi.Info(
        title="rmQ API",
        default_version='v1',
        description="rmQ API Documentation",
    ),
    public=True,
    permission_classes=(permissions.AllowAny,)
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('tasks/',include('user.urls')),
    path('swagger/',schema_view.with_ui('swagger',cache_timeout=0),name='swagger-ui'),
]
