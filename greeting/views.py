from django.shortcuts import render
from .forms import MovieForm

def movie_form(request):
    if request.method == 'POST':
        form = MovieForm(request.POST)
        if form.is_valid():
            movie_obj = form.save()
            return render(request, 'form-data.html', {
                'message': f" {movie_obj.movie} ({movie_obj.release_year})"
            })
    else:
        form = MovieForm()

    return render(request, 'index.html', {'form': form})
