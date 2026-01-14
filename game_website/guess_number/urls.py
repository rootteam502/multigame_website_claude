
from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='guess_number'),
    path('guess/', views.guess, name='guess'),
    path('save/', views.save_score, name='save_guess_score'),
    path('reset/', views.reset, name='reset_guess'),
]
