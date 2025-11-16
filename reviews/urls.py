from django.urls import path
from . import views


urlpatterns = [
    # AVALIAÇÕES
    path('reviews/', views.ReviewCreateListView.as_view(), name='review-create-list'),
    path('reviews/<int:pk>/', views.ReviewRetrievUpdateDestroyView.as_view(), name='review-detail-view'),
]
