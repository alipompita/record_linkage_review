from django.urls import path
from . import views

app_name = 'recordlink_reviews'
urlpatterns = [
    path('', views.review_next, name='review_next'),
    path('pair/<int:pk>/', views.review_detail, name='review_detail'),
    path('pair/<int:pk>/update/', views.review_update, name='review_update'),
]