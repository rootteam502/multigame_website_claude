
from django.db import models

class GuessScore(models.Model):
    player_name = models.CharField(max_length=100)
    attempts = models.IntegerField()
    timestamp = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['attempts', '-timestamp']
    
    def __str__(self):
        return f"{self.player_name} - {self.attempts} lần thử"
