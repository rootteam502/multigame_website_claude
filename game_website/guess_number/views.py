
from django.shortcuts import render, redirect
from django.http import JsonResponse
from .models import GuessScore
import random

def index(request):
    if 'secret_number' not in request.session:
        request.session['secret_number'] = random.randint(1, 100)
        request.session['attempts'] = 0
        request.session['history'] = []
    
    context = {
        'attempts': request.session.get('attempts', 0),
        'history': request.session.get('history', []),
        'leaderboard': GuessScore.objects.all()[:10]
    }
    return render(request, 'guess_number/game.html', context)

def guess(request):
    if request.method == 'POST':
        try:
            guess_num = int(request.POST.get('guess'))
            secret = request.session.get('secret_number')
            attempts = request.session.get('attempts', 0) + 1
            request.session['attempts'] = attempts
            
            history = request.session.get('history', [])
            
            if guess_num < secret:
                message = f"Số {guess_num} quá nhỏ! ⬆️"
                status = 'low'
            elif guess_num > secret:
                message = f"Số {guess_num} quá lớn! ⬇️"
                status = 'high'
            else:
                message = f"🎉 Chính xác! Số bí mật là {secret}!"
                status = 'correct'
            
            history.append({'guess': guess_num, 'message': message, 'attempt': attempts})
            request.session['history'] = history
            
            return JsonResponse({
                'status': status,
                'message': message,
                'attempts': attempts,
                'history': history
            })
        except ValueError:
            return JsonResponse({'status': 'error', 'message': 'Vui lòng nhập số hợp lệ!'})
    
    return JsonResponse({'status': 'error', 'message': 'Invalid request'})

def save_score(request):
    if request.method == 'POST':
        name = request.POST.get('name', 'Anonymous')
        attempts = request.session.get('attempts', 0)
        if attempts > 0:
            GuessScore.objects.create(player_name=name, attempts=attempts)
            return JsonResponse({'status': 'success'})
    return JsonResponse({'status': 'error'})

def reset(request):
    request.session['secret_number'] = random.randint(1, 100)
    request.session['attempts'] = 0
    request.session['history'] = []
    return redirect('guess_number')
