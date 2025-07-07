from django.shortcuts import render, get_object_or_404
from .models import Singer, Song, Comment
from django.shortcuts import redirect, render
from django.utils import timezone
from django.utils.timezone import now
from django.core.paginator import Paginator, PageNotAnInteger, EmptyPage
from django.http import HttpResponse, Http404
from django.db import models
import time


# Create your views here.
def singer_list(request):
    singers = Singer.objects.all()
    paginator = Paginator(singers, 16)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'singer_list.html', {'page_obj': page_obj})


def singer_detail(request, singername):
    singer = Singer.objects.filter(name=singername).first()
    if singer is None:
        raise Http404("Singer not found")
    songs = singer.song_set.all()
    return render(request, 'singer_detail.html', {'singer': singer,
                 'songs': songs})


def song_detail(request, songname):
    song = Song.objects.filter(name=songname).first()
    if not song:
        raise Http404("Song not found")
    if request.method == 'POST':
        content = request.POST.get('comment')
        if content:
            Comment.objects.create(song = song, content = content, created_at = timezone.now())
        return redirect('song-detail', songname = songname)
    comments = song.comments.all().order_by('-created_at')
    return render(request, 'song_detail.html', {
        'song': song,
        'comments': comments,
    })


def comment_delete(request, comment_id, songname):
    comment = get_object_or_404(Comment, id = comment_id)
    comment.delete()
    return redirect('song-detail', songname = songname)



def song_list(request):
    all_songs = Song.objects.all().order_by('name', 'id')  
    seen = set()
    unique_songs = []
    for song in all_songs:
        if song.name not in seen:
            seen.add(song.name)
            unique_songs.append(song)
    paginator = Paginator(unique_songs, 30)  
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    return render(request, "song_list.html", {"page_obj": page_obj})


def search(request):
    query = request.GET.get('q', '')[:20]  
    category = request.GET.get('category')
    start_time = time.time()
    results = []
    total = 0
    if query:
        if category == 'song':
            results = Song.objects.filter(
                models.Q(name__icontains=query) |
                models.Q(singer__name__icontains=query) |
                models.Q(lyrics__icontains=query)
            ).distinct()
        else:
            results = Singer.objects.filter(
                models.Q(name__icontains=query) |
                models.Q(intro__icontains=query)
            ).distinct()
        total = results.count()
    paginator = Paginator(results, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    elapsed = time.time() - start_time
    context = {
        'query': query,
        'category': category,
        'total': total,
        'elapsed': f"{elapsed:.3f}",
        'page_obj': page_obj,
    }
    return render(request, 'search.html', context)


from django.shortcuts import render

def home(request):
    return render(request, 'home.html')