
from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='tic_tac_toe'),
]
