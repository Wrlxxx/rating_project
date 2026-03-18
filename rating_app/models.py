from django.db import models

class Player(models.Model):
    nickname = models.CharField(max_length=100, unique=True)
    level = models.IntegerField(default=1)
    rating = models.IntegerField(default=5000)
    previous_rating = models.IntegerField(default=0)
    previous_position = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-rating']

    def __str__(self):
        return f"{self.nickname} (Lvl {self.level}) - {self.rating}"