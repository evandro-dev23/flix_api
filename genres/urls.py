from django.urls import path
from . import views


urlpatterns = [
    # GENÊROS OBS: ClassBaseView utiliza .as_view()
    path('genres/', views.GenreCreateListView.as_view(), name='genre-create-list'), 
    path('genres/<int:pk>/', views.GenreRetrievUpdateDestroyView.as_view(), name='genre-detail-view'),
]
