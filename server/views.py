# server/views.py
from django.shortcuts import render, get_object_or_404
from .models import Movie, Performance

def home(request):
    movies = Movie.objects.all().order_by('-release_year')
    return render(request, 'index.html', {'movies': movies})

def movie_detail(request, pk):
    movie = get_object_or_404(Movie, pk=pk)
    performances = Performance.objects.filter(movie=movie)
    return render(request, 'movie.html', {
        'movie': movie,
        'performances': performances
    })

def about(request):
    return render(request, 'about.html')