from rest_framework.routers import DefaultRouter
from .views import *
from django.urls import path

router=DefaultRouter()
router.register(
    'posts',
    PostViewSet,
    basename='post'
    )

urlpatterns=router.urls

urlpatterns+=[
    path('register/',RegisterViewSet.as_view(),name='register'),
]