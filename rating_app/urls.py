from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('api/players/', views.get_players, name='get_players'),
    path('api/update/', views.update_ratings, name='update_ratings'),
    path('api/init/', views.init_players, name='init_players'),
    path('api/stats/', views.player_stats, name='player_stats'),  
]