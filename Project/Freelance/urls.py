from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from rest_framework import routers
from .views import *

router = routers.DefaultRouter()
router.register(r'users', UserProfileViewSet, basename='user')
router.register(r'projects', ProjectViewSet, basename='project')
router.register(r'offers', OfferViewSet, basename='offer')

urlpatterns = [
    path('', include(router.urls)),
    path('users/me/', UserDetailAPIView.as_view(), name='user_detail'),
    path('users/<int:pk>/', UserProfileViewSet.as_view({'get': 'retrieve'}), name='user_detail'),
    path('skills/', SkillListAPIView.as_view(), name='skill_list'),
    path('skills/<int:pk>/', SkillDetailAPIView.as_view(), name='skill_detail'),
    path('categories/', CategoryListAPIView.as_view(), name='category_list'),
    path('categories/<int:pk>/', CategoryDetailAPIView.as_view(), name='category_detail'),
    path('projects/list/', ProjectViewSet.as_view({'get': 'list'}), name='project_list'),
    path('projects/<int:pk>', ProjectDetailUpdateAPIView.as_view(), name='project_detail'),
    path('offers/list/', OfferViewSet.as_view({'get': 'list'}), name='offer_list'),
    path('offers/<int:pk>', OfferDetailUpdateAPIView.as_view(), name='offer_detail'),
    path('reviews/', ReviewListAPIView.as_view(), name='review_list'),
    path('reviews/create/', ReviewCreateAPIView.as_view(), name='review_create'),
    path('reviews/<int:pk>/', ReviewDetailAPIView.as_view(), name='review_detail'),
]
