from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProfileViewSet
router = DefaultRouter()
router.register('users', ProfileViewSet, basename='user')
urlpatterns = [
    path('v1/', include((router.urls, 'v1'))),
    # v2 namespace: advanced profile (same endpoints but we register under v2 and could extend)
    path('v2/', include((router.urls, 'v2'))),
]
