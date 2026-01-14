
from django.shortcuts import render

def index(request):
    return render(request, 'memory_game/game.html')
