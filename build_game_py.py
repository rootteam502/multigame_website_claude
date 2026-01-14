#!/usr/bin/env python3
"""
Auto-build Django Multi-Game Website
Chạy file này để tự động tạo website game với menu đầy đủ
"""

import os
import subprocess
import sys

def create_file(path, content):
    """Tạo file với nội dung cho trước"""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"✓ Đã tạo: {path}")

def main():
    print("=" * 60)
    print("🎮 BẮT ĐẦU XÂY DỰNG DJANGO MULTI-GAME WEBSITE")
    print("=" * 60)
    
    # Kiểm tra Django đã cài chưa
    try:
        import django
        print(f"✓ Django {django.get_version()} đã được cài đặt")
    except ImportError:
        print("⚠ Đang cài đặt Django...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "django"])
        print("✓ Đã cài đặt Django")
    
    project_name = "game_website"
    
    # Tạo Django project
    if not os.path.exists(project_name):
        print(f"\n📁 Tạo Django project: {project_name}")
        subprocess.check_call(["django-admin", "startproject", project_name])
        print(f"✓ Đã tạo project: {project_name}")
    
    os.chdir(project_name)
    
    # Tạo các app cho từng game
    games = ['guess_number', 'memory_game', 'tic_tac_toe']
    for game in games:
        if not os.path.exists(game):
            print(f"\n📁 Tạo app: {game}")
            subprocess.check_call([sys.executable, "manage.py", "startapp", game])
            print(f"✓ Đã tạo app: {game}")
    
    # Cập nhật settings.py
    settings_content = """
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
SECRET_KEY = 'django-insecure-game-key-for-development-only'
DEBUG = True
ALLOWED_HOSTS = []

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'guess_number',
    'memory_game',
    'tic_tac_toe',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'game_website.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'game_website.wsgi.application'

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

LANGUAGE_CODE = 'vi'
TIME_ZONE = 'Asia/Ho_Chi_Minh'
USE_I18N = True
USE_TZ = True

STATIC_URL = 'static/'
STATICFILES_DIRS = [BASE_DIR / 'static']
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
"""
    create_file(f"{project_name}/settings.py", settings_content)
    
    # Cập nhật urls.py chính
    urls_content = """
from django.contrib import admin
from django.urls import path, include
from django.views.generic import TemplateView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', TemplateView.as_view(template_name='home.html'), name='home'),
    path('guess-number/', include('guess_number.urls')),
    path('memory-game/', include('memory_game.urls')),
    path('tic-tac-toe/', include('tic_tac_toe.urls')),
]
"""
    create_file(f"{project_name}/urls.py", urls_content)
    
    # Tạo base template với menu
    base_template = """<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{% block title %}Game Center{% endblock %}</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
        }
        
        /* Navigation Menu */
        nav {
            background: rgba(255, 255, 255, 0.95);
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            position: sticky;
            top: 0;
            z-index: 1000;
        }
        .nav-container {
            max-width: 1200px;
            margin: 0 auto;
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 0 20px;
        }
        .logo {
            font-size: 1.8em;
            font-weight: bold;
            background: linear-gradient(135deg, #667eea, #764ba2);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            padding: 15px 0;
        }
        .nav-menu {
            display: flex;
            list-style: none;
            gap: 5px;
        }
        .nav-menu li a {
            display: block;
            padding: 20px 25px;
            text-decoration: none;
            color: #333;
            font-weight: 600;
            transition: all 0.3s;
            position: relative;
        }
        .nav-menu li a:hover {
            background: linear-gradient(135deg, #667eea, #764ba2);
            color: white;
        }
        .nav-menu li a.active {
            background: linear-gradient(135deg, #667eea, #764ba2);
            color: white;
        }
        
        /* Mobile Menu Toggle */
        .menu-toggle {
            display: none;
            background: none;
            border: none;
            font-size: 1.5em;
            cursor: pointer;
            color: #667eea;
        }
        
        /* Content Area */
        .content {
            max-width: 1200px;
            margin: 30px auto;
            padding: 0 20px;
        }
        
        /* Responsive */
        @media (max-width: 768px) {
            .menu-toggle {
                display: block;
            }
            .nav-menu {
                display: none;
                position: absolute;
                top: 100%;
                left: 0;
                right: 0;
                background: white;
                flex-direction: column;
                box-shadow: 0 5px 10px rgba(0,0,0,0.1);
            }
            .nav-menu.active {
                display: flex;
            }
            .nav-menu li a {
                padding: 15px 20px;
            }
        }
    </style>
    {% block extra_css %}{% endblock %}
</head>
<body>
    <nav>
        <div class="nav-container">
            <div class="logo">🎮 Game Center</div>
            <button class="menu-toggle" onclick="toggleMenu()">☰</button>
            <ul class="nav-menu" id="navMenu">
                <li><a href="{% url 'home' %}" {% if request.resolver_match.url_name == 'home' %}class="active"{% endif %}>🏠 Trang Chủ</a></li>
                <li><a href="{% url 'guess_number' %}" {% if 'guess_number' in request.path %}class="active"{% endif %}>🎯 Đoán Số</a></li>
                <li><a href="{% url 'memory_game' %}" {% if 'memory_game' in request.path %}class="active"{% endif %}>🧠 Trí Nhớ</a></li>
                <li><a href="{% url 'tic_tac_toe' %}" {% if 'tic_tac_toe' in request.path %}class="active"{% endif %}>⭕ Caro 3x3</a></li>
            </ul>
        </div>
    </nav>
    
    <div class="content">
        {% block content %}{% endblock %}
    </div>
    
    <script>
        function toggleMenu() {
            document.getElementById('navMenu').classList.toggle('active');
        }
    </script>
    {% block extra_js %}{% endblock %}
</body>
</html>"""
    os.makedirs("templates", exist_ok=True)
    create_file("templates/base.html", base_template)
    
    # Tạo trang home
    home_template = """{% extends 'base.html' %}

{% block title %}Trang Chủ - Game Center{% endblock %}

{% block content %}
<style>
    .home-container {
        text-align: center;
        padding: 40px 20px;
    }
    .home-title {
        font-size: 3em;
        color: white;
        margin-bottom: 20px;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
    }
    .home-subtitle {
        font-size: 1.3em;
        color: rgba(255,255,255,0.9);
        margin-bottom: 50px;
    }
    .game-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
        gap: 30px;
        margin-top: 40px;
    }
    .game-card {
        background: white;
        padding: 40px;
        border-radius: 20px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.2);
        transition: transform 0.3s, box-shadow 0.3s;
        cursor: pointer;
        text-decoration: none;
        color: inherit;
        display: block;
    }
    .game-card:hover {
        transform: translateY(-10px);
        box-shadow: 0 15px 40px rgba(0,0,0,0.3);
    }
    .game-icon {
        font-size: 4em;
        margin-bottom: 20px;
    }
    .game-title {
        font-size: 1.8em;
        color: #667eea;
        margin-bottom: 15px;
        font-weight: bold;
    }
    .game-description {
        color: #666;
        line-height: 1.6;
    }
</style>

<div class="home-container">
    <h1 class="home-title">🎮 Chào Mừng Đến Game Center</h1>
    <p class="home-subtitle">Chọn một trò chơi để bắt đầu vui chơi!</p>
    
    <div class="game-grid">
        <a href="{% url 'guess_number' %}" class="game-card">
            <div class="game-icon">🎯</div>
            <h2 class="game-title">Đoán Số</h2>
            <p class="game-description">
                Thử thách trí tuệ của bạn! Đoán số bí mật từ 1-100 
                với ít lần thử nhất có thể.
            </p>
        </a>
        
        <a href="{% url 'memory_game' %}" class="game-card">
            <div class="game-icon">🧠</div>
            <h2 class="game-title">Trò Chơi Trí Nhớ</h2>
            <p class="game-description">
                Kiểm tra trí nhớ của bạn! Lật các thẻ bài và 
                tìm các cặp giống nhau.
            </p>
        </a>
        
        <a href="{% url 'tic_tac_toe' %}" class="game-card">
            <div class="game-icon">⭕</div>
            <h2 class="game-title">Caro 3x3</h2>
            <p class="game-description">
                Trò chơi cổ điển! Chơi với máy tính và cố gắng 
                tạo thành 3 ô liên tiếp.
            </p>
        </a>
    </div>
</div>
{% endblock %}"""
    create_file("templates/home.html", home_template)
    
    # ================ GAME 1: GUESS NUMBER ================
    print("\n🎯 Tạo game Đoán Số...")
    
    # Models cho Guess Number
    guess_models = """
from django.db import models

class GuessScore(models.Model):
    player_name = models.CharField(max_length=100)
    attempts = models.IntegerField()
    timestamp = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['attempts', '-timestamp']
    
    def __str__(self):
        return f"{self.player_name} - {self.attempts} lần thử"
"""
    create_file("guess_number/models.py", guess_models)
    
    # Views cho Guess Number
    guess_views = """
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
"""
    create_file("guess_number/views.py", guess_views)
    
    # URLs cho Guess Number
    guess_urls = """
from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='guess_number'),
    path('guess/', views.guess, name='guess'),
    path('save/', views.save_score, name='save_guess_score'),
    path('reset/', views.reset, name='reset_guess'),
]
"""
    create_file("guess_number/urls.py", guess_urls)
    
    # Template cho Guess Number
    guess_template = """{% extends 'base.html' %}

{% block title %}Đoán Số - Game Center{% endblock %}

{% block extra_css %}
<style>
    .game-container {
        background: white;
        padding: 40px;
        border-radius: 20px;
        box-shadow: 0 20px 60px rgba(0,0,0,0.3);
        max-width: 600px;
        margin: 0 auto;
    }
    h1 { color: #667eea; text-align: center; margin-bottom: 30px; }
    .game-info {
        background: #f8f9fa;
        padding: 15px;
        border-radius: 10px;
        margin-bottom: 20px;
        text-align: center;
        font-size: 1.2em;
        color: #764ba2;
        font-weight: bold;
    }
    .input-group {
        display: flex;
        gap: 10px;
        margin-bottom: 20px;
    }
    input[type="number"] {
        flex: 1;
        padding: 15px;
        font-size: 1.2em;
        border: 2px solid #ddd;
        border-radius: 10px;
    }
    button {
        padding: 15px 30px;
        font-size: 1.1em;
        border: none;
        border-radius: 10px;
        cursor: pointer;
        font-weight: bold;
        transition: all 0.3s;
    }
    .btn-guess {
        background: #667eea;
        color: white;
    }
    .btn-guess:hover {
        background: #5568d3;
        transform: translateY(-2px);
    }
    .btn-reset {
        background: #e74c3c;
        color: white;
        width: 100%;
    }
    .message {
        padding: 15px;
        border-radius: 10px;
        margin-bottom: 15px;
        text-align: center;
        font-weight: bold;
        display: none;
    }
    .message.show { display: block; }
    .message.low { background: #ffeaa7; color: #d63031; }
    .message.high { background: #74b9ff; color: #0984e3; }
    .message.correct { background: #55efc4; color: #00b894; }
    .history {
        max-height: 200px;
        overflow-y: auto;
        margin-top: 20px;
    }
    .history-item {
        padding: 10px;
        background: #f8f9fa;
        margin-bottom: 5px;
        border-radius: 5px;
    }
    .leaderboard {
        margin-top: 30px;
        padding-top: 20px;
        border-top: 2px solid #eee;
    }
    .score-item {
        display: flex;
        justify-content: space-between;
        padding: 10px;
        background: #f8f9fa;
        margin-bottom: 5px;
        border-radius: 5px;
    }
    .winner-form {
        display: none;
        margin-top: 20px;
        padding: 20px;
        background: #55efc4;
        border-radius: 10px;
    }
    .winner-form.show { display: block; }
</style>
{% endblock %}

{% block content %}
<div class="game-container">
    <h1>🎯 Đoán Số Bí Mật</h1>
    
    <div class="game-info">
        Số lần thử: <span id="attempt-count">{{ attempts }}</span>
    </div>
    
    <div id="message" class="message"></div>
    
    <form id="guess-form">
        {% csrf_token %}
        <div class="input-group">
            <input type="number" id="guess-input" name="guess" min="1" max="100" 
                   placeholder="Nhập số từ 1-100" required autofocus>
            <button type="submit" class="btn-guess">Đoán</button>
        </div>
    </form>
    
    <div id="winner-form" class="winner-form">
        <h3>🎉 Chúc mừng!</h3>
        <form id="save-form">
            {% csrf_token %}
            <input type="text" name="name" placeholder="Nhập tên của bạn" required 
                   style="width: 100%; padding: 10px; margin: 10px 0; border-radius: 5px; border: none;">
            <button type="submit" class="btn-guess" style="width: 100%;">Lưu điểm</button>
        </form>
    </div>
    
    <a href="{% url 'reset_guess' %}">
        <button class="btn-reset">🔄 Chơi lại</button>
    </a>
    
    <div class="history" id="history"></div>
    
    <div class="leaderboard">
        <h3>🏆 Bảng Xếp Hạng</h3>
        {% for score in leaderboard %}
        <div class="score-item">
            <span>{{ forloop.counter }}. {{ score.player_name }}</span>
            <span>{{ score.attempts }} lần</span>
        </div>
        {% empty %}
        <p style="text-align: center; color: #999;">Chưa có người chơi</p>
        {% endfor %}
    </div>
</div>
{% endblock %}

{% block extra_js %}
<script>
    const form = document.getElementById('guess-form');
    const messageDiv = document.getElementById('message');
    const attemptCount = document.getElementById('attempt-count');
    const winnerForm = document.getElementById('winner-form');
    const input = document.getElementById('guess-input');

    form.addEventListener('submit', async (e) => {
        e.preventDefault();
        const formData = new FormData(form);
        const response = await fetch('{% url "guess" %}', {
            method: 'POST',
            body: formData
        });
        const data = await response.json();
        
        messageDiv.textContent = data.message;
        messageDiv.className = 'message show ' + data.status;
        attemptCount.textContent = data.attempts;
        
        if (data.status === 'correct') {
            input.disabled = true;
            winnerForm.classList.add('show');
        } else {
            input.value = '';
            input.focus();
        }
    });

    document.getElementById('save-form').addEventListener('submit', async (e) => {
        e.preventDefault();
        const formData = new FormData(e.target);
        await fetch('{% url "save_guess_score" %}', {
            method: 'POST',
            body: formData
        });
        window.location.href = '{% url "reset_guess" %}';
    });
</script>
{% endblock %}"""
    os.makedirs("guess_number/templates/guess_number", exist_ok=True)
    create_file("guess_number/templates/guess_number/game.html", guess_template)
    
    # ================ GAME 2: MEMORY GAME ================
    print("\n🧠 Tạo game Trí Nhớ...")
    
    memory_views = """
from django.shortcuts import render

def index(request):
    return render(request, 'memory_game/game.html')
"""
    create_file("memory_game/views.py", memory_views)
    
    memory_urls = """
from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='memory_game'),
]
"""
    create_file("memory_game/urls.py", memory_urls)
    
    memory_template = """{% extends 'base.html' %}

{% block title %}Trò Chơi Trí Nhớ - Game Center{% endblock %}

{% block extra_css %}
<style>
    .game-container {
        background: white;
        padding: 40px;
        border-radius: 20px;
        box-shadow: 0 20px 60px rgba(0,0,0,0.3);
        max-width: 600px;
        margin: 0 auto;
    }
    h1 { color: #667eea; text-align: center; margin-bottom: 30px; }
    .stats {
        display: flex;
        justify-content: space-around;
        margin-bottom: 30px;
        font-size: 1.2em;
        font-weight: bold;
    }
    .stat { color: #764ba2; }
    .grid {
        display: grid;
        grid-template-columns: repeat(4, 1fr);
        gap: 10px;
        margin-bottom: 20px;
    }
    .card {
        aspect-ratio: 1;
        background: linear-gradient(135deg, #667eea, #764ba2);
        border-radius: 10px;
        cursor: pointer;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 2em;
        transition: transform 0.3s;
        user-select: none;
    }
    .card:hover { transform: scale(1.05); }
    .card.flipped {
        background: white;
        border: 3px solid #667eea;
    }
    .card.matched {
        background: #55efc4;
        cursor: default;
    }
    .card .icon { display: none; }
    .card.flipped .icon, .card.matched .icon { display: block; }
    .btn-reset {
        width: 100%;
        padding: 15px;
        background: #e74c3c;
        color: white;
        border: none;
        border-radius: 10px;
        font-size: 1.1em;
        cursor: pointer;
        font-weight: bold;
    }
    .winner {
        display: none;
        text-align: center;
        padding: 20px;
        background: #55efc4;
        border-radius: 10px;
        margin-bottom: 20px;
        font-size: 1.3em;
        font-weight: bold;
        color: #00b894;
    }
    .winner.show { display: block; }
</style>
{% endblock %}

{% block content %}
<div class="game-container">
    <h1>🧠 Trò Chơi Trí Nhớ</h1>
    
    <div class="stats">
        <div class="stat">Lượt: <span id="moves">0</span></div>
        <div class="stat">Cặp: <span id="matched">0</span>/8</div>
        <div class="stat">⏱️ <span id="timer">0</span>s</div>
    </div>
    
    <div id="winner" class="winner">
        🎉 Chúc mừng! Bạn hoàn thành trong <span id="final-moves"></span> lượt 
        và <span id="final-time"></span> giây!
    </div>
    
    <div class="grid" id="grid"></div>
    
    <button class="btn-reset" onclick="resetGame()">🔄 Chơi lại</button>
</div>
{% endblock %}

{% block extra_js %}
<script>
    const icons = ['🍎', '🍌', '🍇', '🍊', '🍓', '🍉', '🍒', '🥝'];
    let cards = [...icons, ...icons];
    let flippedCards = [];
    let matchedPairs = 0;
    let moves = 0;
    let timer = 0;
    let timerInterval;

    function shuffle(array) {
        for (let i = array.length - 1; i > 0; i--) {
            const j = Math.floor(Math.random() * (i + 1));
            [array[i], array[j]] = [array[j], array[i]];
        }
        return array;
    }

    function createCard(icon, index) {
        const card = document.createElement('div');
        card.className = 'card';
        card.dataset.icon = icon;
        card.dataset.index = index;
        card.innerHTML = `<span class="icon">${icon}</span>`;
        card.onclick = () => flipCard(card);
        return card;
    }

    function flipCard(card) {
        if (flippedCards.length === 2 || card.classList.contains('flipped') || 
            card.classList.contains('matched')) return;
        
        if (flippedCards.length === 0 && !timerInterval) {
            timerInterval = setInterval(() => {
                timer++;
                document.getElementById('timer').textContent = timer;
            }, 1000);
        }
        
        card.classList.add('flipped');
        flippedCards.push(card);
        
        if (flippedCards.length === 2) {
            moves++;
            document.getElementById('moves').textContent = moves;
            checkMatch();
        }
    }

    function checkMatch() {
        const [card1, card2] = flippedCards;
        
        if (card1.dataset.icon === card2.dataset.icon) {
            card1.classList.add('matched');
            card2.classList.add('matched');
            matchedPairs++;
            document.getElementById('matched').textContent = matchedPairs;
            flippedCards = [];
            
            if (matchedPairs === 8) {
                clearInterval(timerInterval);
                document.getElementById('final-moves').textContent = moves;
                document.getElementById('final-time').textContent = timer;
                document.getElementById('winner').classList.add('show');
            }
        } else {
            setTimeout(() => {
                card1.classList.remove('flipped');
                card2.classList.remove('flipped');
                flippedCards = [];
            }, 1000);
        }
    }

    function initGame() {
        const grid = document.getElementById('grid');
        grid.innerHTML = '';
        cards = shuffle([...icons, ...icons]);
        cards.forEach((icon, index) => {
            grid.appendChild(createCard(icon, index));
        });
    }

    function resetGame() {
        flippedCards = [];
        matchedPairs = 0;
        moves = 0;
        timer = 0;
        clearInterval(timerInterval);
        timerInterval = null;
        document.getElementById('moves').textContent = '0';
        document.getElementById('matched').textContent = '0';
        document.getElementById('timer').textContent = '0';
        document.getElementById('winner').classList.remove('show');
        initGame();
    }

    initGame();
</script>
{% endblock %}"""
    os.makedirs("memory_game/templates/memory_game", exist_ok=True)
    create_file("memory_game/templates/memory_game/game.html", memory_template)
    
    # ================ GAME 3: TIC TAC TOE ================
    print("\n⭕ Tạo game Caro 3x3...")
    
    tictactoe_views = """
from django.shortcuts import render

def index(request):
    return render(request, 'tic_tac_toe/game.html')
"""
    create_file("tic_tac_toe/views.py", tictactoe_views)
    
    tictactoe_urls = """
from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='tic_tac_toe'),
]
"""
    create_file("tic_tac_toe/urls.py", tictactoe_urls)
    
    tictactoe_template = """{% extends 'base.html' %}

{% block title %}Caro 3x3 - Game Center{% endblock %}

{% block extra_css %}
<style>
    .game-container {
        background: white;
        padding: 40px;
        border-radius: 20px;
        box-shadow: 0 20px 60px rgba(0,0,0,0.3);
        max-width: 500px;
        margin: 0 auto;
    }
    h1 { color: #667eea; text-align: center; margin-bottom: 20px; }
    .status {
        text-align: center;
        font-size: 1.5em;
        font-weight: bold;
        margin-bottom: 20px;
        color: #764ba2;
        min-height: 40px;
    }
    .board {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 10px;
        margin-bottom: 20px;
    }
    .cell {
        aspect-ratio: 1;
        background: #f8f9fa;
        border: 3px solid #667eea;
        border-radius: 10px;
        font-size: 3em;
        display: flex;
        align-items: center;
        justify-content: center;
        cursor: pointer;
        transition: all 0.3s;
        user-select: none;
    }
    .cell:hover:not(.filled) {
        background: #e8ebf7;
        transform: scale(1.05);
    }
    .cell.filled { cursor: default; }
    .cell.winner { background: #55efc4; }
    .btn-reset {
        width: 100%;
        padding: 15px;
        background: #e74c3c;
        color: white;
        border: none;
        border-radius: 10px;
        font-size: 1.1em;
        cursor: pointer;
        font-weight: bold;
    }
    .score {
        display: flex;
        justify-content: space-around;
        margin-bottom: 20px;
        font-size: 1.2em;
    }
    .score-item {
        padding: 10px 20px;
        background: #f8f9fa;
        border-radius: 10px;
        font-weight: bold;
    }
</style>
{% endblock %}

{% block content %}
<div class="game-container">
    <h1>⭕ Caro 3x3</h1>
    
    <div class="score">
        <div class="score-item">❌ Bạn: <span id="player-score">0</span></div>
        <div class="score-item">⭕ Máy: <span id="ai-score">0</span></div>
    </div>
    
    <div class="status" id="status">Lượt của bạn!</div>
    
    <div class="board" id="board"></div>
    
    <button class="btn-reset" onclick="resetGame()">🔄 Chơi lại</button>
</div>
{% endblock %}

{% block extra_js %}
<script>
    let board = Array(9).fill(null);
    let currentPlayer = 'X';
    let gameActive = true;
    let playerScore = 0;
    let aiScore = 0;

    const winPatterns = [
        [0,1,2], [3,4,5], [6,7,8],
        [0,3,6], [1,4,7], [2,5,8],
        [0,4,8], [2,4,6]
    ];

    function createBoard() {
        const boardDiv = document.getElementById('board');
        boardDiv.innerHTML = '';
        for (let i = 0; i < 9; i++) {
            const cell = document.createElement('div');
            cell.className = 'cell';
            cell.dataset.index = i;
            cell.onclick = () => handleClick(i);
            boardDiv.appendChild(cell);
        }
    }

    function handleClick(index) {
        if (!gameActive || board[index] || currentPlayer !== 'X') return;
        
        makeMove(index, 'X');
        
        if (gameActive) {
            setTimeout(() => {
                aiMove();
            }, 500);
        }
    }

    function makeMove(index, player) {
        board[index] = player;
        const cell = document.querySelector(`[data-index="${index}"]`);
        cell.textContent = player;
        cell.classList.add('filled');
        
        checkWinner();
    }

    function aiMove() {
        if (!gameActive) return;
        
        let move = getBestMove();
        if (move !== -1) {
            makeMove(move, 'O');
        }
    }

    function getBestMove() {
        // Thử thắng
        for (let i = 0; i < 9; i++) {
            if (!board[i]) {
                board[i] = 'O';
                if (checkWinCondition('O')) {
                    board[i] = null;
                    return i;
                }
                board[i] = null;
            }
        }
        
        // Chặn người chơi
        for (let i = 0; i < 9; i++) {
            if (!board[i]) {
                board[i] = 'X';
                if (checkWinCondition('X')) {
                    board[i] = null;
                    return i;
                }
                board[i] = null;
            }
        }
        
        // Ưu tiên giữa
        if (!board[4]) return 4;
        
        // Chọn góc
        const corners = [0, 2, 6, 8];
        const availableCorners = corners.filter(i => !board[i]);
        if (availableCorners.length > 0) {
            return availableCorners[Math.floor(Math.random() * availableCorners.length)];
        }
        
        // Chọn ô trống bất kỳ
        for (let i = 0; i < 9; i++) {
            if (!board[i]) return i;
        }
        
        return -1;
    }

    function checkWinCondition(player) {
        return winPatterns.some(pattern => 
            pattern.every(index => board[index] === player)
        );
    }

    function checkWinner() {
        for (let pattern of winPatterns) {
            const [a, b, c] = pattern;
            if (board[a] && board[a] === board[b] && board[a] === board[c]) {
                gameActive = false;
                highlightWinner(pattern);
                
                if (board[a] === 'X') {
                    playerScore++;
                    document.getElementById('player-score').textContent = playerScore;
                    document.getElementById('status').textContent = '🎉 Bạn thắng!';
                } else {
                    aiScore++;
                    document.getElementById('ai-score').textContent = aiScore;
                    document.getElementById('status').textContent = '😔 Máy thắng!';
                }
                return;
            }
        }
        
        if (board.every(cell => cell !== null)) {
            gameActive = false;
            document.getElementById('status').textContent = '🤝 Hòa!';
        } else {
            currentPlayer = currentPlayer === 'X' ? 'O' : 'X';
            document.getElementById('status').textContent = 
                currentPlayer === 'X' ? 'Lượt của bạn!' : 'Máy đang suy nghĩ...';
        }
    }

    function highlightWinner(pattern) {
        pattern.forEach(index => {
            document.querySelector(`[data-index="${index}"]`).classList.add('winner');
        });
    }

    function resetGame() {
        board = Array(9).fill(null);
        currentPlayer = 'X';
        gameActive = true;
        document.getElementById('status').textContent = 'Lượt của bạn!';
        createBoard();
    }

    createBoard();
</script>
{% endblock %}"""
    os.makedirs("tic_tac_toe/templates/tic_tac_toe", exist_ok=True)
    create_file("tic_tac_toe/templates/tic_tac_toe/game.html", tictactoe_template)
    
    # Chạy migrations
    print("\n🔄 Đang chạy migrations...")
    subprocess.check_call([sys.executable, "manage.py", "makemigrations"])
    subprocess.check_call([sys.executable, "manage.py", "migrate"])
    print("✓ Đã hoàn thành migrations")
    
    print("\n" + "=" * 60)
    print("✅ ĐÃ XÂY DỰNG THÀNH CÔNG GAME WEBSITE!")
    print("=" * 60)
    print("\n📝 HƯỚNG DẪN CHẠY:")
    print(f"   cd {project_name}")
    print("   python manage.py runserver")
    print("\n🌐 Mở trình duyệt: http://127.0.0.1:8000/")
    print("\n🎮 DANH SÁCH CÁC GAME:")
    print("   1. 🎯 Đoán Số - Đoán số bí mật từ 1-100")
    print("   2. 🧠 Trí Nhớ - Lật thẻ và tìm cặp giống nhau")
    print("   3. ⭕ Caro 3x3 - Chơi caro với máy tính")
    print("\n💡 MỞ RỘNG:")
    print("   - Thêm game mới: Tạo app Django mới")
    print("   - Cập nhật menu: Sửa file templates/base.html")
    print("   - Thêm vào INSTALLED_APPS trong settings.py")
    print("=" * 60)

if __name__ == "__main__":
    main()