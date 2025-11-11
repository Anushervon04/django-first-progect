from django.db import models

class Movie(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    image = models.ImageField(upload_to='movies/')
    duration = models.IntegerField(help_text="Duration in minutes")
    genre = models.CharField(max_length=50, default="Action")
    release_year = models.IntegerField(default=2024)
    
    class Meta:
        db_table = 'movie'
    
    def __str__(self):
        return f"{self.title} ({self.release_year})"

class Performance(models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='performances')
    datetime = models.DateTimeField()
    price = models.DecimalField(max_digits=6, decimal_places=2)
    hall = models.CharField(max_length=50)
    available_seats = models.IntegerField(default=100)
    
    class Meta:
        ordering = ['datetime']
    
    def __str__(self):
        return f"{self.movie.title} - {self.datetime}"