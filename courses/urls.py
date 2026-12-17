from django.urls import path

from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('course/<int:pk>/', views.course_detail, name='course_detail'),
    path('recommended/', views.recommended, name='recommended'),
]
