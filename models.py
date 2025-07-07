from django.db import models
from django.utils import timezone

# Create your models here.
class Singer(models.Model):
    name = models.CharField(max_length = 25, unique = True)
    intro = models.TextField(blank = True)
    img = models.ImageField(upload_to = 'img/singer/', blank = True, null = True)
    url = models.URLField(blank = True)

    def __str__(self):
        return str(self.name)
    

class Song(models.Model):
    singer = models.ForeignKey(Singer, on_delete = models.CASCADE)
    name = models.CharField(max_length = 50, unique = True)
    img = models.ImageField(upload_to = "img/song/", blank = True, null = True)
    url = models.URLField(blank = True)
    lyrics = models.TextField(blank = True)

    def __str__(self):
        return str(self.name)
    

class Comment(models.Model):
    song = models.ForeignKey(Song, on_delete=models.CASCADE, related_name='comments')
    content = models.TextField()
    created_at = models.DateTimeField(default=timezone.now)