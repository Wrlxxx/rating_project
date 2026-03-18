from django.shortcuts import render
from django.http import JsonResponse
from .models import Player
import random
import math

def index(request):
    return render(request, 'rating_app/index.html')

def get_players(request):
    players = Player.objects.all()[:50]  
    data = []
    position = 1
    
    for player in players:
        trend = 'same'
        if player.previous_position > 0:
            if position < player.previous_position:
                trend = 'up'
            elif position > player.previous_position:
                trend = 'down'
        
        data.append({
            'id': player.id,
            'position': position,
            'nickname': player.nickname,
            'level': player.level,
            'rating': player.rating,
            'trend': trend
        })
        position += 1
    
    return JsonResponse(data, safe=False)

def update_ratings(request):
    all_players = Player.objects.all().order_by('-rating')
    for idx, player in enumerate(all_players):
        player.previous_position = idx + 1
        player.save()
    
    # обновление рейта
    for player in all_players:
        player.previous_rating = player.rating
        
        change = random.randint(-20, 30) # 20-50
        player.rating += change
        
        if player.rating < 0:
            player.rating = 0
        
        if random.random() < 0.08:  # 8% шанс
            player.level += 1
            player.rating += 50
        
        player.save()
    
    return JsonResponse({
        'status': 'success', 
        'message': 'Рейтинги обновлены',
        'updated_count': len(all_players)
    })

def init_players(request):
    Player.objects.all().delete()
    
    prefixes = ['Pro', 'Super', 'Mega', 'Ultra', 'Dark', 'Light', 'Fire', 'Ice', 
                'Thunder', 'Shadow', 'Night', 'Storm', 'Dragon', 'Phoenix', 'Wolf']
    
    suffixes = ['Player', 'Gamer', 'Hunter', 'Killer', 'Master', 'Lord', 'King', 
                'Queen', 'Wizard', 'Knight', 'Warrior', 'Mage', 'Assassin', 'Tank']
    
    created_players = []
    for i in range(35):
        nickname = f"{random.choice(prefixes)}{random.choice(suffixes)}{random.randint(1, 999)}"
        level = random.randint(1, 30)
        rating = random.randint(1000, 8000)
        
        player = Player.objects.create(
            nickname=nickname,
            level=level,
            rating=rating,
            previous_rating=rating,
            previous_position=i+1
        )
        created_players.append({
            'nickname': player.nickname,
            'level': player.level,
            'rating': player.rating
        })
    
    return JsonResponse({
        'status': 'success', 
        'message': f'Создано {len(created_players)} игроков',
        'players': created_players[:5]  
    })

def player_stats(request):
    """Дополнительный метод для получения статистики"""
    total_players = Player.objects.count()
    avg_rating = Player.objects.aggregate(avg=models.Avg('rating'))['avg']
    max_rating = Player.objects.order_by('-rating').first()
    
    return JsonResponse({
        'total_players': total_players,
        'avg_rating': round(avg_rating, 2) if avg_rating else 0,
        'top_player': {
            'nickname': max_rating.nickname if max_rating else None,
            'rating': max_rating.rating if max_rating else 0
        } if max_rating else None
    })