from django.urls import path
from . import views


urlpatterns = [
    # FILMES
    path('movies/', views.MovieCreateListView.as_view(), name='movies-create-list'),
    path('movies/<int:pk>/', views.MovieRetrievUpdateDestroyView.as_view, name='movies-detail-view'),
    path('movies/stats/', views.MovieStatisView.as_view(), name='movie-statis-view'),
]
