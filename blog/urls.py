from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='get_all_posts'),
]