from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='home'),
    path('send-message/', views.send_message, name='send_message'),  # Home route
]