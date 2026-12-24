from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import *

router = DefaultRouter()
router.register('categories', CategoryViewSet, basename='categories')


urlpatterns = [
    path('', include(router.urls)),
    path('books/', BookView.as_view(), name='book-list-create'),
    path('books/<int:pk>/', BookDetail.as_view(), name='book-detail'),
    path('books/<int:pk>/request/', RequestBook.as_view(), name='book-request'),
    path('requests/', MyRequests.as_view(), name='my-requests'),
    path('requests/<int:pk>/', RequestDetail.as_view(), name='request-detail'),

]