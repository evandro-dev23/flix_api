from django.urls import path
from . import views


urlpatterns = [
    # ATORES
    path('actors/', views.ActorCreateListView.as_view(), name='actor-create-list'),
    path('actors/<int:pk>/', views.ActorRetrievUpdateDestroyView.as_view(), name='actor-detail-view'),
]
