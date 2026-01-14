
from django.shortcuts import render

def index(request):
    return render(request, 'tic_tac_toe/game.html')
