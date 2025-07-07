from django.urls import path
from . import views

urlpatterns = [
    path('', views.song_list, name = 'song-list'),
    path('<str:songname>/', views.song_detail, name = 'song-detail'),
    path('<str:songname>/comment/<int:comment_id>/delete/', views.comment_delete, name = 'comment-delete'),
]
